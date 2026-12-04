"""Read a metabolite table from a compound download as a table.

A metabolite download states one compound per row: its name, its PubChem compound
identifier and a group it belongs to, with a run of further measurement columns
the file does not label. The download concatenates that table with a differently
shaped header-and-rows trait table, so this decoder reads only the wide rows, one
row per compound row, taking the name, the compound identifier and the group and
skipping the unlabelled measurements. It selects no row, resolves no identifier
and changes no value.
"""

from __future__ import annotations

import csv
from collections.abc import Iterator, Sequence
from pathlib import Path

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

MACDB_KIND = InstructionKind("source_relation", "macdb")
MACDB_FORMAT = "macdb"

HEADER = ("line", "name", "pubchem_cid", "group")
_WIDTH = 15


def compound_rows(path: str) -> Iterator[tuple[str, ...]]:
    """Each wide compound row, in file order, with its ordinal among them."""
    ordinal = 0
    with open(path, encoding="utf-8", errors="replace") as stream:
        for line in stream:
            parts = line.rstrip("\n").split("\t")
            if len(parts) != _WIDTH:
                continue
            ordinal += 1
            yield (
                str(ordinal),
                parts[0].strip(),
                parts[1].strip(),
                parts[_WIDTH - 1].strip(),
            )


class MacdbPlanner:
    """Plan one source step for each compound table the graph reads."""

    component_id = "macdb"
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
                    MACDB_KIND,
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


class MacdbExecutor:
    """Write the compound rows as a table and expose the declared columns."""

    kinds = (MACDB_KIND,)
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
            raise ValueError("a macdb step requires a column list")
        columns = [str(column) for column in declared]
        destination = cached_output("macdb", location)

        def decode(target: Path) -> None:
            written = 0
            with target.open("w", newline="", encoding="utf-8") as sink:
                writer = csv.writer(sink, delimiter="\t")
                writer.writerow(HEADER)
                for row in compound_rows(location):
                    writer.writerow(row)
                    written += 1
            if not written:
                raise RuntimeError(
                    f"the download at '{location}' states no compound row"
                )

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
                f"the download at '{location}' has no column for the declared "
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
    return layout.format == MACDB_FORMAT


def _location(table: AssetTable) -> str:
    layout = table.asset.layout
    if layout is None:
        raise ValueError("a macdb table requires a layout")
    member = layout.members.get(table.relation_name)
    if member is None:
        return str(layout.locator)
    return f"{str(layout.locator).rstrip('/')}/{member}"


__all__ = [
    "MACDB_FORMAT",
    "MACDB_KIND",
    "MacdbExecutor",
    "MacdbPlanner",
    "compound_rows",
]
