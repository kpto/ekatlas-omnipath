"""Read a UniProt flat-file's cross-references as a table.

A UniProt knowledgebase file states one entry per block of code-labelled lines,
the blocks separated by ``//``. This decoder reads the entry's primary accession
from its ``AC`` line and each declared cross-reference from its ``DR`` lines, one
row per accession and cross-reference, and writes them as a delimited table. It
selects no entry, resolves no identifier and changes no value.
"""

from __future__ import annotations

import csv
import gzip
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

UNIPROT_FLATFILE_KIND = InstructionKind("source_relation", "uniprot_flatfile")
UNIPROT_FLATFILE_FORMAT = "uniprot_flatfile"


def _opened(path: str, member: str = ""):
    raw_header = Path(path).read_bytes()[:2]
    if raw_header == b"PK":
        with ZipFile(path) as bundle:
            names = [name for name in bundle.namelist() if not name.endswith("/")]
            chosen = member if member in names else next(
                (name for name in names if member and name.endswith(member)), ""
            )
            if not chosen:
                chosen = names[0] if names else ""
            if not chosen:
                raise RuntimeError(f"the archive at '{path}' holds no file")
            import io

            return io.TextIOWrapper(bundle.open(chosen), encoding="utf-8", errors="replace")
    if raw_header == b"\x1f\x8b" or path.endswith(".gz"):
        return gzip.open(path, "rt", encoding="utf-8", errors="replace")
    return open(path, encoding="utf-8", errors="replace")


def cross_reference_rows(
    path: str,
    systems: Sequence[str],
    member: str = "",
    name_system: str = "",
) -> list[tuple[str, str, str]]:
    """Each declared cross-reference's accession, system and first field.

    The entry's primary accession is the first on its ``AC`` line; a ``DR`` line
    whose system the declaration names supplies one row, its first field after the
    system the identifier the entry states in that system. When ``name_system`` is
    stated, the entry's own name (the first field of its ``ID`` line) also supplies
    one row, keyed by that system, so a consumer can resolve the entry's name.
    """
    wanted = {system.strip().upper() for system in systems if system.strip()}
    rows: list[tuple[str, str, str]] = []
    accession = ""
    entry_name = ""
    with _opened(path, member) as stream:
        for line in stream:
            if line.startswith("ID   "):
                entry_name = line[5:].split()[0] if line[5:].split() else ""
            elif line.startswith("AC   "):
                accession = line[5:].split(";", 1)[0].strip()
            elif line.startswith("DR   "):
                body = line[5:]
                system, _, remainder = body.partition(";")
                system = system.strip()
                if system.upper() in wanted:
                    value = remainder.split(";", 1)[0].strip()
                    if accession and value:
                        rows.append((accession, system, value))
            elif line.startswith("//"):
                if name_system and accession and entry_name:
                    rows.append((accession, name_system, entry_name))
                accession = ""
                entry_name = ""
    return rows


class UniprotFlatFilePlanner:
    """Plan one source step for each UniProt flat-file table the graph reads."""

    component_id = "uniprot_flatfile"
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
                    UNIPROT_FLATFILE_KIND,
                    {
                        "relation": table.relation,
                        "location": _location(table),
                        "member": _property(table, "member"),
                        "systems": _property(table, "systems"),
                        "name_system": _property(table, "name_system"),
                        "where": _property(table, "where"),
                        "columns": [column.name for column in table.columns],
                    },
                ),
            )
            for table in asset_tables(model)
            if _handles(table)
        )


class UniprotFlatFileExecutor:
    """Write the entry cross-references as a table and expose the columns."""

    kinds = (UNIPROT_FLATFILE_KIND,)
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
            raise ValueError("a uniprot flat-file step requires a column list")
        columns = [str(column) for column in declared]
        systems = [
            part.strip()
            for part in str(payload.get("systems") or "").split(",")
            if part.strip()
        ]
        destination = cached_output(
            "uniprot_flatfile",
            location,
            str(payload.get("member") or ""),
            *columns,
            ",".join(systems),
            str(payload.get("name_system") or ""),
        )

        def decode(target: Path) -> None:
            rows = cross_reference_rows(
                location,
                systems,
                str(payload.get("member") or ""),
                str(payload.get("name_system") or ""),
            )
            if not rows:
                raise RuntimeError(
                    f"the flat file at '{location}' states no cross-reference row"
                )
            with target.open("w", newline="", encoding="utf-8") as sink:
                writer = csv.writer(sink, delimiter="\t")
                writer.writerow(columns)
                writer.writerows(rows)

        materialise(destination, decode)

        relations = context.resources.get(DuckDbService).relations
        escaped = str(destination).replace("'", "''")
        scan = f"read_csv('{escaped}', delim='\t', header = true, all_varchar = true)"
        available = {
            str(entry[0])
            for entry in relations.query(f"DESCRIBE SELECT * FROM {scan}").fetchall()
        }
        missing = [column for column in columns if column not in available]
        if missing:
            raise RuntimeError(
                f"the flat file at '{location}' has no column for the declared "
                f"field(s) {', '.join(repr(name) for name in missing)}"
            )
        select = ", ".join(f'"{column}"' for column in columns)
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
    return layout.format == UNIPROT_FLATFILE_FORMAT


def _property(table: AssetTable, name: str) -> str:
    layout = table.asset.layout
    if layout is None:
        return ""
    return str(layout.properties.get(name, ""))


def _location(table: AssetTable) -> str:
    layout = table.asset.layout
    if layout is None:
        raise ValueError("a uniprot flat-file table requires a layout")
    member = layout.members.get(table.relation_name)
    if member is None:
        return str(layout.locator)
    return f"{str(layout.locator).rstrip('/')}/{member}"


__all__ = [
    "UNIPROT_FLATFILE_FORMAT",
    "UNIPROT_FLATFILE_KIND",
    "UniprotFlatFileExecutor",
    "UniprotFlatFilePlanner",
    "cross_reference_rows",
]
