"""Read a UniProt PDB cross-reference listing as a table.

A UniProt release ships a listing that names, per PDB entry, the entries'
resolution and the Swiss-Prot entries it maps to, one accession in parentheses per
mapped entry and continuation lines for an entry with many. This decoder reads the
listing's data section, takes the PDB code from the start of each entry line and
each accession from the parentheses, one row per entry and accession. It selects
no entry, resolves no accession and changes no value.
"""

from __future__ import annotations

import csv
import gzip
import re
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

PDB_UNIPROT_KIND = InstructionKind("source_relation", "pdb_uniprot")
PDB_UNIPROT_FORMAT = "pdb_uniprot"

_ENTRY = re.compile(r"^[0-9A-Za-z]{4}\s")
_ACCESSION = re.compile(r"\(([A-Z0-9]{6,10})\)")


def _lines(path: str, member: str = ""):
    raw = Path(path).read_bytes()
    if raw[:2] == b"PK":
        with ZipFile(path) as bundle:
            names = [name for name in bundle.namelist() if not name.endswith("/")]
            chosen = member if member in names else next(
                (name for name in names if member and name.endswith(member)), ""
            )
            raw = bundle.read(chosen or (names[0] if names else ""))
    if raw[:2] == b"\x1f\x8b":
        raw = gzip.decompress(raw)
    return raw.decode("utf-8", "replace").splitlines()


def pair_rows(path: str, member: str = "") -> list[tuple[str, str]]:
    """Each PDB entry and the accession it maps to, in the listing's order."""
    rows: list[tuple[str, str]] = []
    started = False
    entry = ""
    for line in _lines(path, member):
        if not started:
            if line.startswith("____"):
                started = True
            continue
        if not line.strip():
            continue
        if _ENTRY.match(line):
            entry = line[:4]
        for match in _ACCESSION.finditer(line):
            if entry:
                rows.append((entry, match.group(1)))
    return rows


class PdbUniprotPlanner:
    """Plan one source step for each PDB-UniProt table the graph reads."""

    component_id = "pdb_uniprot"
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
                    PDB_UNIPROT_KIND,
                    {
                        "relation": table.relation,
                        "location": _location(table),
                        "member": _property(table, "member"),
                        "columns": [column.name for column in table.columns],
                    },
                ),
            )
            for table in asset_tables(model)
            if _handles(table)
        )


class PdbUniprotExecutor:
    """Write the entry-accession pairs as a table and expose the columns."""

    kinds = (PDB_UNIPROT_KIND,)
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
            raise ValueError("a pdb-uniprot step requires a column list")
        columns = [str(column) for column in declared]
        destination = cached_output(
            "pdb_uniprot", location, str(payload.get("member") or ""), *columns
        )

        def decode(target: Path) -> None:
            rows = pair_rows(location, str(payload.get("member") or ""))
            if not rows:
                raise RuntimeError(f"the listing at '{location}' states no pair")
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
                f"the listing at '{location}' has no column for the declared "
                f"field(s) {', '.join(repr(name) for name in missing)}"
            )
        select = ", ".join(f'"{column}"' for column in columns)
        relation = relations.view(
            str(payload["relation"]), f"SELECT {select} FROM {scan}"
        )
        return succeeded(context, relation)


def _handles(table: AssetTable) -> bool:
    layout = table.asset.layout
    if layout is None:
        return False
    return layout.format == PDB_UNIPROT_FORMAT


def _property(table: AssetTable, name: str) -> str:
    layout = table.asset.layout
    if layout is None:
        return ""
    return str(layout.properties.get(name, ""))


def _location(table: AssetTable) -> str:
    layout = table.asset.layout
    if layout is None:
        raise ValueError("a pdb-uniprot table requires a layout")
    member = layout.members.get(table.relation_name)
    if member is None:
        return str(layout.locator)
    return f"{str(layout.locator).rstrip('/')}/{member}"


__all__ = [
    "PDB_UNIPROT_FORMAT",
    "PDB_UNIPROT_KIND",
    "PdbUniprotExecutor",
    "PdbUniprotPlanner",
    "pair_rows",
]
