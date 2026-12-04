"""Read the quoted record lines of a semi-structured listing as a table.

Some resources state a hierarchy as one listing whose branch lines carry no
delimiter and whose leaf lines are a quoted record: a comma-separated list of
quoted fields, indented under the branches. This decoder keeps only the lines
that open with a quote, parses each as a quoted record, and takes each declared
column from the field position the asset names, so a branch line contributes no
row and a field the record does not state is empty. It selects no record and
changes no value.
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

QUOTED_RECORDS_KIND = InstructionKind("source_relation", "quoted_records")
QUOTED_RECORDS_FORMAT = "quoted_records"


def _text(path: str, member: str = "") -> str:
    raw = Path(path).read_bytes()
    if raw[:2] == b"PK":
        with ZipFile(path) as bundle:
            names = [name for name in bundle.namelist() if not name.endswith("/")]
            chosen = member if member in names else next(
                (name for name in names if member and name.endswith(member)), ""
            )
            if not chosen:
                chosen = names[0] if names else ""
            if not chosen:
                raise RuntimeError(f"the archive at '{path}' holds no file")
            raw = bundle.read(chosen)
    if raw[:2] == b"\x1f\x8b":
        return gzip.decompress(raw).decode("utf-8", "replace")
    return raw.decode("utf-8", "replace")


def record_rows(
    path: str, fields: Sequence[tuple[str, int]], member: str = ""
) -> list[list[str]]:
    """Each quoted record's declared fields, in file order.

    ``fields`` pairs a declared column name with the zero-based position of the
    field to read on each quoted record line. A line that does not open with a
    quote is a branch line and contributes no row.
    """
    text = _text(path, member)
    rows: list[list[str]] = []
    for line in text.splitlines():
        stripped = line.strip()
        if not stripped.startswith('"'):
            continue
        parsed = next(csv.reader([stripped]))
        rows.append(
            [
                parsed[position] if position < len(parsed) else ""
                for _, position in fields
            ]
        )
    return rows


class QuotedRecordsPlanner:
    """Plan one source step for each quoted-record table the graph reads."""

    component_id = "quoted_records"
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
                    QUOTED_RECORDS_KIND,
                    {
                        "relation": table.relation,
                        "location": _location(table),
                        "member": _property(table, "member"),
                        "fields": _property(table, "fields"),
                        "where": _property(table, "where"),
                        "columns": [column.name for column in table.columns],
                    },
                ),
            )
            for table in asset_tables(model)
            if _handles(table)
        )


class QuotedRecordsExecutor:
    """Write the quoted record lines as a table and expose the declared columns."""

    kinds = (QUOTED_RECORDS_KIND,)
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
            raise ValueError("a quoted-records step requires a column list")
        columns = [str(column) for column in declared]

        fields = _positions(str(payload.get("fields") or ""), columns)
        destination = cached_output(
            "quoted_records",
            location,
            str(payload.get("member") or ""),
            str(payload.get("fields") or ""),
            *columns,
        )

        def decode(target: Path) -> None:
            fields = _positions(str(payload.get("fields") or ""), columns)
            rows = record_rows(location, fields, str(payload.get("member") or ""))
            if not rows:
                raise RuntimeError(
                    f"the file at '{location}' states no quoted record line"
                )
            with target.open("w", newline="", encoding="utf-8") as sink:
                writer = csv.writer(sink)
                writer.writerow(columns)
                writer.writerows(rows)

        materialise(destination, decode)

        relations = context.resources.get(DuckDbService).relations
        escaped = str(destination).replace("'", "''")
        scan = f"read_csv('{escaped}', header = true, all_varchar = true)"
        available = {
            str(entry[0])
            for entry in relations.query(f"DESCRIBE SELECT * FROM {scan}").fetchall()
        }
        missing = [column for column in columns if column not in available]
        if missing:
            raise RuntimeError(
                f"the file at '{location}' has no column for the declared field(s) "
                f"{', '.join(repr(name) for name in missing)}"
            )
        select = ", ".join(f'"{column}"' for column in columns)
        # A declared row predicate restricts the rows the asset reads, so a
        # listing whose records mix what the graph keys can be read as the part
        # the graph's scope names. The predicate names the declared columns.
        predicate = str(payload.get("where") or "").strip()
        query = f"SELECT {select} FROM {scan}"
        if predicate:
            query = f"SELECT * FROM ({query}) WHERE ({predicate})"
        relation = relations.view(str(payload["relation"]), query)
        return succeeded(context, relation)


def _positions(declared: str, columns: Sequence[str]) -> list[tuple[str, int]]:
    """The field position each declared column reads, from the asset's mapping.

    The mapping is a comma-separated list of ``name=position`` pairs; a declared
    column the mapping omits reads the position that matches its own order.
    """
    stated = {
        name.strip(): int(position)
        for name, _, position in (
            part.partition("=") for part in declared.split(",") if part.strip()
        )
        if name.strip() and position.strip()
    }
    return [
        (column, stated[column] if column in stated else index)
        for index, column in enumerate(columns)
    ]


def _handles(table: AssetTable) -> bool:
    layout = table.asset.layout
    if layout is None:
        return False
    return layout.format == QUOTED_RECORDS_FORMAT


def _property(table: AssetTable, name: str) -> str:
    layout = table.asset.layout
    if layout is None:
        return ""
    return str(layout.properties.get(name, ""))


def _location(table: AssetTable) -> str:
    layout = table.asset.layout
    if layout is None:
        raise ValueError("a quoted-records table requires a layout")
    member = layout.members.get(table.relation_name)
    if member is None:
        return str(layout.locator)
    return f"{str(layout.locator).rstrip('/')}/{member}"


__all__ = [
    "QUOTED_RECORDS_FORMAT",
    "QUOTED_RECORDS_KIND",
    "QuotedRecordsExecutor",
    "QuotedRecordsPlanner",
    "record_rows",
]
