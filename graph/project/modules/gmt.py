"""Read a gene-set file's lines as a table, one row per set.

A gene-set file states one set per line: an identifier, a description and the
set's members, separated by tabs. The member count varies from line to line, so
the line cannot be read as fixed columns. This decoder writes the identifier and
the description as they are, and the members as one delimited text value in the
line's order, then lets the engine scan the table. It selects no set, expands no
member and changes no value.
"""

from __future__ import annotations

import csv
import gzip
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

GMT_KIND = InstructionKind("source_relation", "gmt")
GMT_FORMAT = "gmt"


def set_rows(path: str) -> list[tuple[str, str, str]]:
    """Each set's identifier, description and tab-joined members, in file order."""
    rows: list[tuple[str, str, str]] = []
    opener = gzip.open if path.endswith(".gz") else open
    with opener(path, "rt", encoding="utf-8", errors="replace") as handle:
        for line in handle:
            stripped = line.rstrip("\n")
            if not stripped:
                continue
            parts = stripped.split("\t")
            identifier = parts[0]
            description = parts[1] if len(parts) > 1 else ""
            members = "\t".join(parts[2:])
            rows.append((identifier, description, members))
    return rows


class GmtPlanner:
    """Plan one source step for each gene-set table the graph reads."""

    component_id = "gmt"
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
                    GMT_KIND,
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


class GmtExecutor:
    """Write the gene-set lines as a table and expose the declared columns."""

    kinds = (GMT_KIND,)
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
            raise ValueError("a gmt step requires a column list")
        columns = [str(column) for column in declared]

        rows = set_rows(location)
        if not rows:
            raise RuntimeError(f"the gene-set file at '{location}' holds no set")
        destination = Path(mkdtemp(prefix="ekatlas-gmt-")) / "sets.tsv"
        with destination.open("w", newline="", encoding="utf-8") as sink:
            writer = csv.writer(sink, delimiter="\t")
            writer.writerow(columns)
            writer.writerows(rows)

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
                f"the gene-set file at '{location}' has no column for the declared "
                f"field(s) {', '.join(repr(name) for name in missing)}; it exposes "
                f"{', '.join(sorted(map(repr, available)))}"
            )
        select = ", ".join(f'"{column}"' for column in columns)
        relation = relations.view(str(payload["relation"]), f"SELECT {select} FROM {scan}")
        return succeeded(context, relation)


def _handles(table: AssetTable) -> bool:
    layout = table.asset.layout
    if layout is None:
        return False
    return layout.format == GMT_FORMAT


def _location(table: AssetTable) -> str:
    layout = table.asset.layout
    if layout is None:
        raise ValueError("a gmt table requires a layout")
    member = layout.members.get(table.relation_name)
    if member is None:
        return str(layout.locator)
    return f"{str(layout.locator).rstrip('/')}/{member}"


__all__ = ["GMT_FORMAT", "GMT_KIND", "GmtExecutor", "GmtPlanner", "set_rows"]
