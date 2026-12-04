"""Read a delimited text file whose columns are not lowercase identifiers.

The shipped reader addresses a source column by its declared name, quoted, so a
file whose header is ``ENTITYA`` or ``sign.decision`` cannot be read by it. This
adapter decodes such a file as it is: it scans the file as delimited text with
the layout's delimiter, and exposes every declared column under its declared
name, taken from the file's own header after the same normalisation the
declaration uses (lowercase, every run of non-alphanumeric characters becomes
one underscore). It selects no rows, joins nothing and changes no value.
"""

from collections.abc import Sequence
from pathlib import Path
from shutil import copyfileobj
from tempfile import mkdtemp
from zipfile import ZipFile

from ekatlas.distribution import GraphBlueprint
from ekatlas.distribution.model.public.artifacts import CoreArtifactTypes
from ekatlas.distribution.modules.duckdb import DuckDbService
from ekatlas.distribution.modules.runtime import (
    instruction_payload,
    skipped,
    succeeded,
)
from ekatlas.distribution.service.internal import AssetTable, asset_tables
from ekatlas.kernel import (
    DisruptedExecutionContext,
    ExecutionContext,
    Instruction,
    InstructionKind,
    Output,
    PlanContext,
    Step,
    StepOutcome,
)

from project.modules.cache import cached_output, materialise

HEADERED_TEXT_KIND = InstructionKind("source_relation", "headered_text")
HEADERED_TEXT_FORMAT = "headered-text"
MITAB_FORMAT = "mitab"
ACCEPTED_FORMATS = (HEADERED_TEXT_FORMAT, MITAB_FORMAT)


def normalised(name: str) -> str:
    """The declared name for a source column, from the column's own header."""
    runs: list[str] = []
    for character in name:
        if character.isalnum():
            runs.append(character.lower())
        elif runs and runs[-1] != "_":
            runs.append("_")
    return "".join(runs).strip("_")


def boundary_normalised(name: str) -> str:
    """The same name with a separator where a letter meets a digit.

    A header such as ``CD4 Cells`` becomes ``cd4_cells`` under the rule above and
    ``cd_4_cells`` under a rule that separates the letter and digit runs; the
    framework states a declared field's name under the second rule, so a decoder
    that only knows the first cannot address such a column (F-42).
    """
    runs: list[str] = []
    previous = ""
    for character in name:
        if character.isalnum():
            if previous and previous[-1].isdigit() != character.isdigit():
                runs.append("_")
            runs.append(character.lower())
        elif runs and runs[-1] != "_":
            runs.append("_")
        previous = character
    return "".join(runs).strip("_")


class HeaderedTextPlanner:
    """Plan one source step for each headered-text table the graph reads."""

    component_id = "headered_text"
    version = "1"
    runtime_fields = ()

    def plan(self, model: GraphBlueprint, context: PlanContext) -> Sequence[Step]:
        del context
        return tuple(
            Step(
                component=self.component_id,
                name=f"source.{table.relation_name}",
                inputs=(),
                outputs=(Output(CoreArtifactTypes.table(table.relation_name)),),
                instruction=Instruction(
                    HEADERED_TEXT_KIND,
                    {
                        "relation": table.relation,
                        "location": _location(table),
                        "delimiter": _delimiter(table),
                        "skip": _skip(table),
                        "member": _member(table),
                        "tar_member": _property(table, "tar_member"),
                        "all_varchar": _property(table, "all_varchar"),
                        "nullstr": _property(table, "nullstr"),
                        "header": _property(table, "header"),
                        "filename": _property(table, "filename"),
                        "strict_mode": _property(table, "strict_mode"),
                        "auto_detect": _property(table, "auto_detect"),
                        "ignore_errors": _property(table, "ignore_errors"),
                        "null_padding": _property(table, "null_padding"),
                        "where": _property(table, "where"),
                        "qualify": _property(table, "qualify"),
                        "compression": _property(table, "compression"),
                        "encoding": _property(table, "encoding"),
                        "quote": _property(table, "quote"),
                        "escape": _property(table, "escape"),
                        "columns": [column.name for column in table.columns],
                    },
                ),
            )
            for table in asset_tables(model)
            if _handles(table)
        )


class HeaderedTextExecutor:
    """Expose the file's declared columns under their declared names."""

    kinds = (HEADERED_TEXT_KIND,)
    resources = (DuckDbService,)

    def execute(
        self,
        context: ExecutionContext | DisruptedExecutionContext,
        instruction: Instruction,
    ) -> StepOutcome:
        if isinstance(context, DisruptedExecutionContext):
            return skipped(context)
        payload = instruction_payload(instruction)
        relations = context.resources.get(DuckDbService).relations
        location = str(payload["location"])
        member = payload.get("member")
        if isinstance(member, str) and member:
            location = _extracted(location, member)
        tar_member = payload.get("tar_member")
        if isinstance(tar_member, str) and tar_member:
            location = _from_tar(location, tar_member)
        location = location.replace("'", "''")
        delimiter = str(payload["delimiter"]).replace("'", "''")
        skip = int(str(payload.get("skip", 0)) or 0)
        options = ""
        if str(payload.get("all_varchar", "")).strip().lower() in {
            "true",
            "1",
            "yes",
        }:
            options += ", all_varchar = true"
        if str(payload.get("filename", "")).strip().lower() in {"true", "1", "yes"}:
            options += ", filename = true"
        if str(payload.get("strict_mode", "")).strip().lower() in {"false", "0", "no"}:
            options += ", strict_mode = false"
        if str(payload.get("null_padding", "")).strip().lower() in {"true", "1", "yes"}:
            options += ", null_padding = true"
        nullstr = str(payload.get("nullstr", "")).replace("'", "''")
        if nullstr:
            options += f", nullstr = '{nullstr}'"
        compression = str(payload.get("compression") or "").strip()
        if compression:
            options += f", compression = '{compression}'"
        # A file that mixes encodings - ascii rows beside a few latin-1 names -
        # is decoded by the stated encoding rather than skipped row by row.
        encoding = str(payload.get("encoding") or "").strip()
        if encoding:
            options += f", encoding = '{encoding}'"
        # 'none' states that the file quotes nothing, which the reader needs when
        # its sniffer would otherwise reject a column value as an open quote.
        quote = str(payload.get("quote") or "").strip()
        if quote:
            options += f", quote = '{'' if quote.lower() == 'none' else quote}'"
        escape = str(payload.get("escape") or "").strip()
        if escape:
            options += f", escape = '{'' if escape.lower() == 'none' else escape}'"
        declared = payload["columns"]
        if not isinstance(declared, list):
            raise ValueError("a headered-text step requires a column list")
        columns = [str(column) for column in declared]
        # A file whose layout the reader's sniffer cannot determine - a flat file
        # with a prose header or fixed columns - is read as one text column of the
        # declared shape, so a relation can state its fields itself.
        if str(payload.get("auto_detect", "")).strip().lower() in {"false", "0", "no"}:
            spec = ", ".join(f"'{column}': 'VARCHAR'" for column in columns)
            options += f", auto_detect = false, columns = {{{spec}}}"
        if str(payload.get("ignore_errors", "")).strip().lower() in {"true", "1", "yes"}:
            options += ", ignore_errors = true"
        has_header = str(payload.get("header", "")).strip().lower() not in {
            "false",
            "0",
            "no",
        }
        # A zero skip is omitted rather than written: the reader's sniffer
        # rejects a compressed file when skip is stated as zero.
        skipping = f", skip = {skip}" if skip else ""
        scan = (
            f"read_csv('{location}', delim='{delimiter}', "
            f"header = {str(has_header).lower()}{skipping}{options})"
        )

        described = list(
            relations.query(f"DESCRIBE SELECT * FROM {scan}").fetchall()
        )
        if has_header:
            by_name = {normalised(str(row[0])): str(row[0]) for row in described}
            # A declared name may be stated under either rule.
            for row in described:
                by_name.setdefault(boundary_normalised(str(row[0])), str(row[0]))
            picked = {column: by_name.get(column) for column in columns}
        else:
            positional = [str(row[0]) for row in described]
            picked = {
                column: (
                    positional[position]
                    if position < len(positional)
                    else None
                )
                for position, column in enumerate(columns)
            }
        missing = [column for column, source in picked.items() if source is None]
        if missing:
            exposed = ", ".join(sorted(map(repr, (str(row[0]) for row in described))))
            raise RuntimeError(
                f"the source at '{payload['location']}' has no column for the "
                f"declared field(s) {', '.join(repr(name) for name in missing)}; "
                f"it exposes {exposed}"
            )
        select = ", ".join(
            f'"{picked[column]}" AS "{column}"' for column in columns
        )
        # A declared row predicate restricts the rows the asset reads, so a
        # source whose file mixes species or record kinds can be read as the
        # part the graph's scope names without changing the file.
        predicate = str(payload.get("where") or "").strip()
        # A declared qualify predicate may use window functions, which a WHERE
        # clause cannot, so the source is wrapped before either is applied.
        qualify = str(payload.get("qualify") or "").strip()
        base = f"SELECT {select} FROM {scan}"
        if predicate or qualify:
            query = f"SELECT * FROM ({base})"
            if predicate:
                query += f" WHERE ({predicate})"
            if qualify:
                query += f" QUALIFY ({qualify})"
        else:
            query = base
        relation = relations.view(str(payload["relation"]), query)
        return succeeded(context, relation)


def _handles(table: AssetTable) -> bool:
    layout = table.asset.layout
    if layout is None:
        return False
    return layout.format in ACCEPTED_FORMATS


def _location(table: AssetTable) -> str:
    layout = table.asset.layout
    if layout is None:
        raise ValueError("a headered-text table requires a layout")
    member = layout.members.get(table.relation_name)
    if member is None:
        return str(layout.locator)
    return f"{str(layout.locator).rstrip('/')}/{member}"


def _delimiter(table: AssetTable) -> str:
    layout = table.asset.layout
    if layout is None:
        return "\t"
    return str(layout.properties.get("delimiter", "\t"))


def _skip(table: AssetTable) -> int:
    layout = table.asset.layout
    if layout is None:
        return 0
    return int(str(layout.properties.get("skip", 0)) or 0)


def _member(table: AssetTable) -> str:
    layout = table.asset.layout
    if layout is None:
        return ""
    return str(layout.properties.get("member", ""))


def _property(table: AssetTable, name: str) -> str:
    layout = table.asset.layout
    if layout is None:
        return ""
    return str(layout.properties.get(name, ""))


def _from_tar(archive: str, member: str) -> str:
    """Copy one member of a tar archive to a cached file and return its path."""
    from tarfile import open as open_tar

    with open_tar(archive) as bundle:
        names = [entry.name for entry in bundle.getmembers() if entry.isfile()]
        chosen = member if member in names else next(
            (name for name in names if name.endswith(member)), ""
        )
        if not chosen:
            raise RuntimeError(
                f"the archive at '{archive}' has no member matching {member!r}; "
                f"it holds {', '.join(sorted(map(repr, names)))}"
            )
        source = bundle.extractfile(chosen)
        if source is None:
            raise RuntimeError(f"the member {chosen!r} cannot be read")
        target = cached_output(
            "headered_text", archive, chosen, suffix=Path(chosen).suffix or ".dat"
        )

        def copy(scratch: Path) -> None:
            scratch.write_bytes(source.read())

        materialise(target, copy)
    return str(target)


def _extracted(archive: str, member: str) -> str:
    """Copy the named member of a zip archive to a scratch file and return its path.

    The member is matched exactly, or by suffix when an archive names its member
    with a version the declaration does not pin. A member pattern containing a
    wildcard extracts every non-empty member it matches and returns the pattern
    of the scratch copies, so a resource that ships one table per file reads as
    one table; an empty member cannot be sniffed and is skipped.
    """
    from fnmatch import fnmatch

    with ZipFile(archive) as bundle:
        names = bundle.namelist()
        if "*" in member or "?" in member:
            directory = Path(mkdtemp(prefix="ekatlas-decode-"))
            chosen = [
                name
                for name in names
                if fnmatch(Path(name).name, member)
                and bundle.getinfo(name).file_size > 0
            ]
            if not chosen:
                raise RuntimeError(
                    f"the archive at '{archive}' has no non-empty member matching "
                    f"{member!r}; it holds {len(names)} members"
                )
            for name in chosen:
                target = directory / Path(name).name
                with bundle.open(name) as source, target.open("wb") as sink:
                    copyfileobj(source, sink, 1024 * 1024)
            return str(directory / member)
        chosen = member if member in names else next(
            (name for name in names if name.endswith(member)), ""
        )
        if not chosen:
            raise RuntimeError(
                f"the archive at '{archive}' has no member matching {member!r}; "
                f"it holds {', '.join(sorted(map(repr, names)))}"
            )
        target = cached_output(
            "headered_text", archive, chosen, suffix=Path(chosen).suffix or ".dat"
        )

        def copy(scratch: Path) -> None:
            # Stream the member: an exchange-format archive can hold a table
            # larger than memory, and the copy is the adapter's own scratch step.
            with bundle.open(chosen) as source, scratch.open("wb") as sink:
                copyfileobj(source, sink, 1024 * 1024)

        materialise(target, copy)
    return str(target)


__all__ = [
    "ACCEPTED_FORMATS",
    "HEADERED_TEXT_FORMAT",
    "HEADERED_TEXT_KIND",
    "MITAB_FORMAT",
    "HeaderedTextExecutor",
    "HeaderedTextPlanner",
    "normalised",
]
