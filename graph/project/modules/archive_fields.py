"""Read one row per member file of an archive, taking declared fields by pattern.

A resource can ship one small file per entity inside an archive, each file naming
its entity in its file name and stating its fields in free text. This decoder
reads every member with a declared suffix, takes the entity key from the member's
name, and takes each declared field as the one capture group of its pattern on the
file's first match. It selects no file, resolves no value and changes no value.
"""

from __future__ import annotations

import csv
import gzip
import io
import re
import tarfile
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

ARCHIVE_FIELDS_KIND = InstructionKind("source_relation", "archive_fields")
ARCHIVE_FIELDS_FORMAT = "archive_fields"


def _text_members(path: str, suffix: str) -> list[tuple[str, str]]:
    """Each member with the declared suffix as (base name, decoded text)."""
    found: list[tuple[str, str]] = []
    if path.endswith((".tar.gz", ".tgz", ".tar")):
        mode = "r:gz" if path.endswith((".tar.gz", ".tgz")) else "r"
        with tarfile.open(path, mode) as bundle:
            for entry in bundle.getmembers():
                if not entry.isfile() or not entry.name.endswith(suffix):
                    continue
                stream = bundle.extractfile(entry)
                if stream is None:
                    continue
                found.append((
                    Path(entry.name).name[: -len(suffix)],
                    stream.read().decode("utf-8", "replace"),
                ))
    elif path.endswith(".zip"):
        with ZipFile(path) as bundle:
            for name in bundle.namelist():
                if name.endswith("/") or not name.endswith(suffix):
                    continue
                found.append((
                    Path(name).name[: -len(suffix)],
                    bundle.read(name).decode("utf-8", "replace"),
                ))
    else:
        raw = Path(path).read_bytes()
        if raw[:2] == b"\x1f\x8b":
            raw = gzip.decompress(raw)
        found.append((Path(path).name[: -len(suffix)] if suffix else Path(path).name,
                      raw.decode("utf-8", "replace")))
    return found


def field_rows(
    path: str, suffix: str, fields: Sequence[tuple[str, str]]
) -> list[list[str]]:
    """Each member's key and its declared field values, in archive order."""
    compiled = [(name, re.compile(pattern)) for name, pattern in fields]
    rows: list[list[str]] = []
    for key, text in _text_members(path, suffix):
        row = [key]
        for _, pattern in compiled:
            found = pattern.search(text)
            if found is None:
                row.append("")
            elif found.groups():
                row.append(found.group(1))
            else:
                row.append(found.group(0))
        rows.append(row)
    return rows


class ArchiveFieldsPlanner:
    """Plan one source step for each archive-field table the graph reads."""

    component_id = "archive_fields"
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
                    ARCHIVE_FIELDS_KIND,
                    {
                        "relation": table.relation,
                        "location": _location(table),
                        "suffix": _property(table, "suffix"),
                        "fields": _property(table, "fields"),
                        "where": _property(table, "where"),
                        "columns": [column.name for column in table.columns],
                    },
                ),
            )
            for table in asset_tables(model)
            if _handles(table)
        )


class ArchiveFieldsExecutor:
    """Write the member fields as a table and expose the declared columns."""

    kinds = (ARCHIVE_FIELDS_KIND,)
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
            raise ValueError("an archive-fields step requires a column list")
        columns = [str(column) for column in declared]
        destination = cached_output(
            "archive_fields",
            location,
            str(payload.get("suffix") or ""),
            str(payload.get("fields") or ""),
            *columns,
        )

        def decode(target: Path) -> None:
            fields = _field_spec(str(payload.get("fields") or ""), columns[1:])
            rows = field_rows(location, str(payload.get("suffix") or ""), fields)
            if not rows:
                raise RuntimeError(f"the archive at '{location}' states no member")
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
                f"the archive at '{location}' has no column for the declared "
                f"field(s) {', '.join(repr(name) for name in missing)}"
            )
        select = ", ".join(f'"{column}"' for column in columns)
        predicate = str(payload.get("where") or "").strip()
        query = f"SELECT {select} FROM {scan}"
        if predicate:
            query = f"SELECT * FROM ({query}) WHERE ({predicate})"
        relation = relations.view(str(payload["relation"]), query)
        return succeeded(context, relation)


def _field_spec(declared: str, columns: Sequence[str]) -> list[tuple[str, str]]:
    """The pattern each declared field reads, from ``name=pattern`` tokens."""
    stated = {}
    for part in declared.split(","):
        if not part.strip() or "=" not in part:
            continue
        name, _, pattern = part.partition("=")
        stated[name.strip()] = pattern.strip()
    return [(column, stated.get(column, "")) for column in columns]


def _handles(table: AssetTable) -> bool:
    layout = table.asset.layout
    if layout is None:
        return False
    return layout.format == ARCHIVE_FIELDS_FORMAT


def _property(table: AssetTable, name: str) -> str:
    layout = table.asset.layout
    if layout is None:
        return ""
    return str(layout.properties.get(name, ""))


def _location(table: AssetTable) -> str:
    layout = table.asset.layout
    if layout is None:
        raise ValueError("an archive-fields table requires a layout")
    member = layout.members.get(table.relation_name)
    if member is None:
        return str(layout.locator)
    return f"{str(layout.locator).rstrip('/')}/{member}"


__all__ = [
    "ARCHIVE_FIELDS_FORMAT",
    "ARCHIVE_FIELDS_KIND",
    "ArchiveFieldsExecutor",
    "ArchiveFieldsPlanner",
    "field_rows",
]
