"""Read a FASTA file's headers as a table, one row per record.

A FASTA file is a sequence container: each record is a header line and the
sequence lines that follow it. This decoder writes the header lines as a table
under the declared column name and lets the engine scan it, so a relation can
state what each header says. It reads no sequence, selects no record and changes
no value.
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

FASTA_KIND = InstructionKind("source_relation", "fasta")
FASTA_FORMAT = "fasta"


def _opened(path: str) -> list[str]:
    raw = Path(path).read_bytes()
    if raw[:2] == b"\x1f\x8b":
        text = gzip.decompress(raw).decode("utf-8", "replace")
    elif raw[:3] == b"BZh":
        text = bz2.decompress(raw).decode("utf-8", "replace")
    elif raw[:6] == b"\xfd7zXZ\x00":
        text = lzma.decompress(raw).decode("utf-8", "replace")
    else:
        text = raw.decode("utf-8", "replace")
    return [line for line in text.splitlines() if line.startswith(">")]


class FastaPlanner:
    """Plan one source step for each FASTA table the graph reads."""

    component_id = "fasta"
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
                    FASTA_KIND,
                    {
                        "relation": table.relation,
                        "location": _location(table),
                        "columns": [column.name for column in table.columns],
                    },
                ),
            )
            for table in asset_tables(model)
            if _handles(table)
        )


class FastaExecutor:
    """Write the header lines as a table and expose the declared column."""

    kinds = (FASTA_KIND,)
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
        if not isinstance(declared, list) or len(declared) != 1:
            raise ValueError("a fasta step requires exactly one column")
        column = str(declared[0])

        destination = cached_output("fasta", location, column)

        def decode(target: Path) -> None:
            headers = _opened(location)
            if not headers:
                raise RuntimeError(f"the fasta file at '{location}' states no header")
            with target.open("w", newline="", encoding="utf-8") as sink:
                writer = csv.writer(sink, delimiter="\t")
                writer.writerow([column])
                for header in headers:
                    writer.writerow([header])

        materialise(destination, decode)

        relations = context.resources.get(DuckDbService).relations
        escaped = str(destination).replace("'", "''")
        scan = f"read_csv('{escaped}', delim='\\t', header = true, all_varchar = true)"
        relation = relations.view(
            str(payload["relation"]), f'SELECT "{column}" FROM {scan}'
        )
        return succeeded(context, relation)


def _handles(table: AssetTable) -> bool:
    layout = table.asset.layout
    if layout is None:
        return False
    return layout.format == FASTA_FORMAT


def _location(table: AssetTable) -> str:
    layout = table.asset.layout
    if layout is None:
        raise ValueError("a fasta table requires a layout")
    member = layout.members.get(table.relation_name)
    if member is None:
        return str(layout.locator)
    return f"{str(layout.locator).rstrip('/')}/{member}"


__all__ = ["FASTA_FORMAT", "FASTA_KIND", "FastaExecutor", "FastaPlanner"]
