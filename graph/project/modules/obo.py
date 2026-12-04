"""Read an ontology file's term stanzas as a table.

An ontology file states one block per term, each a list of ``tag: value`` lines.
This decoder reads ``[Term]`` blocks, keeps the identifier, the name and the
first parent, writes them as a delimited table under the declared column names,
and lets the engine scan it. It selects no term, joins nothing and changes no
value.
"""

from __future__ import annotations

import bz2
import csv
import gzip
import lzma
from collections.abc import Sequence
from pathlib import Path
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

OBO_KIND = InstructionKind("source_relation", "obo")
OBO_FORMAT = "obo"


def term_rows(path: str, member: str = "") -> list[tuple[str, str, str]]:
    """Each term's identifier, name and first parent, in the file's order."""
    terms: list[tuple[str, str, str]] = []
    identifier = name = parent = ""
    in_term = False

    def flush() -> None:
        nonlocal identifier, name, parent
        if in_term and identifier:
            terms.append((identifier, name, parent))
        identifier = name = parent = ""

    for line in _opened(path, member):
            stripped = line.rstrip("\n")
            if stripped.startswith("["):
                flush()
                in_term = stripped.strip() == "[Term]"
                continue
            if not in_term:
                continue
            if stripped.startswith("id: "):
                identifier = stripped[4:].strip()
            elif stripped.startswith("name: "):
                name = stripped[6:].strip()
            elif stripped.startswith("is_a: ") and not parent:
                parent = stripped[6:].split("!")[0].strip()
    flush()
    return terms


def _opened(path: str, member: str = "") -> list[str]:
    """The file as text, decompressing the container the resource shipped it in.

    When the container is a zip archive, ``member`` names the file inside it to
    read; its absence takes the first non-directory member.
    """
    raw = Path(path).read_bytes()
    if raw[:2] == b"PK":
        with ZipFile(path) as bundle:
            names = [name for name in bundle.namelist() if not name.endswith("/")]
            chosen = member if member in names else next(
                (name for name in names if member and name.endswith(member)), ""
            )
            if not chosen:
                chosen = next(
                    (name for name in names if name.endswith(".obo")),
                    names[0] if names else "",
                )
            if not chosen:
                raise RuntimeError(f"the archive at '{path}' holds no file")
            raw = bundle.read(chosen)
    if raw[:2] == b"\x1f\x8b":
        return gzip.decompress(raw).decode("utf-8", "replace").splitlines(True)
    if raw[:3] == b"BZh":
        return bz2.decompress(raw).decode("utf-8", "replace").splitlines(True)
    if raw[:6] == b"\xfd7zXZ\x00":
        return lzma.decompress(raw).decode("utf-8", "replace").splitlines(True)
    return raw.decode("utf-8", "replace").splitlines(True)


class OboPlanner:
    """Plan one source step for each ontology table the graph reads."""

    component_id = "obo"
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
                    OBO_KIND,
                    {
                        "relation": table.relation,
                        "location": _location(table),
                        "member": _property(table, "member"),
                        "where": _property(table, "where"),
                        "columns": [column.name for column in table.columns],
                    },
                ),
            )
            for table in asset_tables(model)
            if _handles(table)
        )


class OboExecutor:
    """Write the term stanzas as a table and expose the declared columns."""

    kinds = (OBO_KIND,)
    resources = (DuckDbService,)

    def execute(
        self,
        context: ExecutionContext | DisruptedExecutionContext,
        instruction: Instruction,
    ) -> StepOutcome:
        if isinstance(context, DisruptedExecutionContext):
            return skipped(context)
        payload = instruction_payload(instruction)
        location = str(payload["location"])
        declared = payload["columns"]
        if not isinstance(declared, list):
            raise ValueError("an obo step requires a column list")
        columns = [str(column) for column in declared]

        destination = cached_output(
            "obo", location, str(payload.get("member") or ""), *columns
        )

        def decode(target: Path) -> None:
            rows = term_rows(location, str(payload.get("member") or ""))
            if not rows:
                raise RuntimeError(f"the ontology at '{location}' holds no term")
            with target.open("w", newline="", encoding="utf-8") as sink:
                writer = csv.writer(sink, delimiter="\t")
                writer.writerow(columns)
                writer.writerows(rows)

        materialise(destination, decode)

        relations = context.resources.get(DuckDbService).relations
        escaped = str(destination).replace("'", "''")
        scan = f"read_csv('{escaped}', delim='\t', header = true)"
        available = {
            str(entry[0])
            for entry in relations.query(f"DESCRIBE SELECT * FROM {scan}").fetchall()
        }
        missing = [column for column in columns if column not in available]
        if missing:
            raise RuntimeError(
                f"the ontology at '{location}' has no column for the declared "
                f"field(s) {', '.join(repr(name) for name in missing)}; it exposes "
                f"{', '.join(sorted(map(repr, available)))}"
            )
        select = ", ".join(f'"{column}"' for column in columns)
        # A vocabulary file may define terms from another vocabulary as well as its
        # own; a declared predicate reads the stanzas the asset is about.
        predicate = str(payload.get("where") or "").strip()
        query = f"SELECT {select} FROM {scan}"
        if predicate:
            query = f"SELECT * FROM ({query}) WHERE ({predicate})"
        relation = relations.view(str(payload["relation"]), query)
        return succeeded(context, relation)


def _handles(table: AssetTable) -> bool:
    layout = table.asset.layout
    if layout is None:
        return False
    return layout.format == OBO_FORMAT


def _property(table: AssetTable, name: str) -> str:
    layout = table.asset.layout
    if layout is None:
        return ""
    return str(layout.properties.get(name, ""))


def _location(table: AssetTable) -> str:
    layout = table.asset.layout
    if layout is None:
        raise ValueError("an obo table requires a layout")
    member = layout.members.get(table.relation_name)
    if member is None:
        return str(layout.locator)
    return f"{str(layout.locator).rstrip('/')}/{member}"


__all__ = ["OBO_FORMAT", "OBO_KIND", "OboExecutor", "OboPlanner", "term_rows"]
