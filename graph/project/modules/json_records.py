"""Read a record list's cross-references from a JSON document as a table.

A resource can ship a JSON document whose top level names a list of records, each
record carrying an identifier and an object of cross-reference systems, each
system a list of identifiers. This decoder reads one row per record and
cross-reference, taking the record's identifier and the system's identifiers as
they are written. It selects no record, resolves no identifier and changes no
value.
"""

from __future__ import annotations

import csv
import gzip
import json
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

JSON_RECORDS_KIND = InstructionKind("source_relation", "json_records")
JSON_RECORDS_FORMAT = "json_records"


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
            raw = bundle.read(chosen)
    if raw[:2] == b"\x1f\x8b":
        raw = gzip.decompress(raw)
    return raw.decode("utf-8", "replace")


def record_rows(
    path: str,
    record_key: str,
    id_key: str,
    reference_key: str,
    systems: Sequence[str],
    member: str = "",
) -> list[tuple[str, str, str]]:
    """Each record's identifier and one row per cross-reference identifier."""
    document = json.loads(_text(path, member))
    records = document.get(record_key, [])
    wanted = [system.strip() for system in systems if system.strip()]
    rows: list[tuple[str, str, str]] = []
    if not isinstance(records, list):
        return rows
    for record in records:
        if not isinstance(record, dict):
            continue
        identifier = str(record.get(id_key, ""))
        by_system = record.get(reference_key) or {}
        if not isinstance(by_system, dict):
            continue
        for system in wanted:
            values = by_system.get(system) or []
            if not isinstance(values, list):
                values = [values]
            for value in values:
                rows.append((identifier, system, str(value)))
    return rows


class JsonRecordsPlanner:
    """Plan one source step for each JSON cross-reference table the graph reads."""

    component_id = "json_records"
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
                    JSON_RECORDS_KIND,
                    {
                        "relation": table.relation,
                        "location": _location(table),
                        "member": _property(table, "member"),
                        "record_key": _property(table, "record_key"),
                        "id_key": _property(table, "id_key"),
                        "reference_key": _property(table, "reference_key"),
                        "systems": _property(table, "systems"),
                        "columns": [column.name for column in table.columns],
                    },
                ),
            )
            for table in asset_tables(model)
            if _handles(table)
        )


class JsonRecordsExecutor:
    """Write the record cross-references as a table and expose the columns."""

    kinds = (JSON_RECORDS_KIND,)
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
            raise ValueError("a json-records step requires a column list")
        columns = [str(column) for column in declared]
        systems = [
            part.strip()
            for part in str(payload.get("systems") or "").split(",")
            if part.strip()
        ]
        destination = cached_output(
            "json_records",
            location,
            str(payload.get("member") or ""),
            str(payload.get("record_key") or ""),
            str(payload.get("reference_key") or "annotation"),
            ",".join(systems),
            *columns,
        )

        def decode(target: Path) -> None:
            rows = record_rows(
                location,
                str(payload.get("record_key") or ""),
                str(payload.get("id_key") or "id"),
                str(payload.get("reference_key") or "annotation"),
                systems,
                str(payload.get("member") or ""),
            )
            if not rows:
                raise RuntimeError(
                    f"the document at '{location}' states no cross-reference row"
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
                f"the document at '{location}' has no column for the declared "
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
    return layout.format == JSON_RECORDS_FORMAT


def _property(table: AssetTable, name: str) -> str:
    layout = table.asset.layout
    if layout is None:
        return ""
    return str(layout.properties.get(name, ""))


def _location(table: AssetTable) -> str:
    layout = table.asset.layout
    if layout is None:
        raise ValueError("a json-records table requires a layout")
    member = layout.members.get(table.relation_name)
    if member is None:
        return str(layout.locator)
    return f"{str(layout.locator).rstrip('/')}/{member}"


__all__ = [
    "JSON_RECORDS_FORMAT",
    "JSON_RECORDS_KIND",
    "JsonRecordsExecutor",
    "JsonRecordsPlanner",
]
