"""Read a record file's delimited rows, each carrying the header above it.

Some resources state a record as a header line followed by one or more delimited
rows that belong to it, such as a substrate line followed by its peptide, site and
kinase rows. This decoder writes one table row per body line, with the header that
precedes it as the first column and the body's fields after it, in the order the
declaration names them. It reads no other structure, joins nothing and changes no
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

RECORDS_KIND = InstructionKind("source_relation", "fasta_records")
RECORDS_FORMAT = "fasta_records"


def _lines(path: str) -> list[str]:
    raw = Path(path).read_bytes()
    if raw[:2] == b"\x1f\x8b":
        text = gzip.decompress(raw).decode("utf-8", "replace")
    elif raw[:3] == b"BZh":
        text = bz2.decompress(raw).decode("utf-8", "replace")
    elif raw[:6] == b"\xfd7zXZ\x00":
        text = lzma.decompress(raw).decode("utf-8", "replace")
    else:
        text = raw.decode("utf-8", "replace")
    return text.splitlines()


def record_rows(
    path: str, marker: str, delimiter: str, fields: int
) -> list[list[str]]:
    """One row per body line, with the header above it prepended."""
    rows: list[list[str]] = []
    current = ""
    for line in _lines(path):
        if line.startswith(marker):
            current = line[len(marker):].strip()
            continue
        if not current or not line.strip():
            continue
        parts = line.split(delimiter)
        body = [parts[index] if index < len(parts) else "" for index in range(fields)]
        rows.append([current, *body])
    return rows


class FastaRecordsPlanner:
    """Plan one source step for each record table the graph reads."""

    component_id = "fasta_records"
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
                    RECORDS_KIND,
                    {
                        "relation": table.relation,
                        "location": _location(table),
                        "marker": _property(table, "marker") or ">",
                        "delimiter": _property(table, "delimiter") or "\t",
                        "columns": [column.name for column in table.columns],
                    },
                ),
            )
            for table in asset_tables(model)
            if _handles(table)
        )


class FastaRecordsExecutor:
    """Write the record's body lines as a table, with the header as a column."""

    kinds = (RECORDS_KIND,)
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
        marker = str(payload.get("marker") or ">")
        delimiter = str(payload.get("delimiter") or "\t")
        declared = payload["columns"]
        if not isinstance(declared, list) or len(declared) < 2:
            raise ValueError(
                "a record step requires a header column and at least one body column"
            )
        columns = [str(column) for column in declared]

        destination = cached_output(
            "fasta_records", location, marker, delimiter, *columns
        )

        def decode(target: Path) -> None:
            rows = record_rows(location, marker, delimiter, len(columns) - 1)
            if not rows:
                raise RuntimeError(
                    f"the record file at '{location}' states no body row"
                )
            with target.open("w", newline="", encoding="utf-8") as sink:
                writer = csv.writer(sink, delimiter="\t")
                writer.writerow(columns)
                writer.writerows(rows)

        materialise(destination, decode)

        relations = context.resources.get(DuckDbService).relations
        escaped = str(destination).replace("'", "''")
        scan = f"read_csv('{escaped}', delim='\\t', header = true, all_varchar = true)"
        select = ", ".join(f'"{column}"' for column in columns)
        relation = relations.view(
            str(payload["relation"]), f"SELECT {select} FROM {scan}"
        )
        return succeeded(context, relation)


def _handles(table: AssetTable) -> bool:
    layout = table.asset.layout
    if layout is None:
        return False
    return layout.format == RECORDS_FORMAT


def _property(table: AssetTable, name: str) -> str:
    layout = table.asset.layout
    if layout is None:
        return ""
    return str(layout.properties.get(name, ""))


def _location(table: AssetTable) -> str:
    layout = table.asset.layout
    if layout is None:
        raise ValueError("a record table requires a layout")
    member = layout.members.get(table.relation_name)
    if member is None:
        return str(layout.locator)
    return f"{str(layout.locator).rstrip('/')}/{member}"


__all__ = [
    "RECORDS_FORMAT",
    "RECORDS_KIND",
    "FastaRecordsExecutor",
    "FastaRecordsPlanner",
    "record_rows",
]
