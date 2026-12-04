"""Read a structure-data file's records as a table.

An SDF holds one molecule per record, separated by a line of four dollar signs,
each record carrying a molfile block and then data fields written as a name line
(``> <NAME>``) and its value. This decoder selects the declared data fields from
each record, writes them as a delimited table with the declared column names, and
lets the engine scan it. It selects no records, joins nothing and changes no
value.
"""

from __future__ import annotations

import csv
import re
from collections.abc import Sequence
from pathlib import Path
from shutil import copyfileobj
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

SDF_KIND = InstructionKind("source_relation", "sdf")
SDF_FORMAT = "sdf"
_TERMINATOR = "$$$$"


def _normalised(name: str) -> str:
    """The declared name for a source field, from the field's own name."""
    runs: list[str] = []
    for character in name:
        if character.isalnum():
            runs.append(character.lower())
        elif runs and runs[-1] != "_":
            runs.append("_")
    return "".join(runs).strip("_")


def _open(path: str):
    """Open a text file, sniffing a gzip container from its bytes."""
    import gzip

    with open(path, "rb") as probe:
        magic = probe.read(2)
    if magic == b"\x1f\x8b":
        return gzip.open(path, "rt", encoding="utf-8", errors="replace")
    return open(path, "r", encoding="utf-8", errors="replace")


def _field_name(line: str) -> str:
    """The data field's name from its header line, as ``NAME``."""
    start = line.find("<")
    end = line.find(">", start + 1)
    if start != -1 and end != -1:
        return line[start + 1: end].strip()
    return line.lstrip(">").strip()


def record_rows(path: str, columns: Sequence[str]) -> list[list[str]]:
    """The declared data fields of every record the file holds, in order."""
    normalised_columns = {_normalised(column): column for column in columns}
    rows: list[list[str]] = []
    fields: dict[str, str] = {}
    pending: str | None = None
    buffer: list[str] = []

    def flush() -> None:
        nonlocal pending, buffer
        if pending is not None:
            fields[pending] = "; ".join(part for part in buffer if part)
        pending = None
        buffer = []

    with _open(path) as stream:
        for line in stream:
            line = line.rstrip("\r\n")
            if line == _TERMINATOR:
                flush()
                rows.append(
                    [
                        fields.get(_normalised(column), "")
                        for column in columns
                    ]
                )
                fields = {}
                continue
            if line.lstrip().startswith(">"):
                flush()
                pending = _normalised(_field_name(line))
                continue
            if pending is not None:
                if line.strip() == "":
                    flush()
                else:
                    buffer.append(line.strip())
    flush()
    if fields:
        rows.append(
            [fields.get(_normalised(column), "") for column in columns]
        )
    return rows


class SdfPlanner:
    """Plan one source step for each SDF table the graph reads."""

    component_id = "sdf"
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
                    SDF_KIND,
                    {
                        "relation": table.relation,
                        "location": _location(table),
                        "member": _member(table),
                        "columns": [column.name for column in table.columns],
                    },
                ),
            )
            for table in asset_tables(model)
            if _handles(table)
        )


class SdfExecutor:
    """Write the selected data fields of each record as a table."""

    kinds = (SDF_KIND,)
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
        member = str(payload.get("member") or "").strip()
        declared = payload["columns"]
        if not isinstance(declared, list):
            raise ValueError("an sdf step requires a column list")
        columns = [str(column) for column in declared]

        header = [_normalised(column) for column in columns]
        destination = cached_output("sdf", location, member, *columns)

        def decode(target: Path) -> None:
            source = _extracted(location, member) if member else location
            rows = record_rows(source, columns)
            with target.open("w", newline="", encoding="utf-8") as sink:
                writer = csv.writer(sink, delimiter="\t")
                writer.writerow(header)
                writer.writerows(rows)

        materialise(destination, decode)

        relations = context.resources.get(DuckDbService).relations
        escaped = str(destination).replace("'", "''")
        scan = (
            f"read_csv('{escaped}', delim='\\t', header = true, "
            f"all_varchar = true)"
        )
        available = {
            str(entry[0])
            for entry in relations.query(f"DESCRIBE SELECT * FROM {scan}").fetchall()
        }
        missing = [column for column in columns if column not in available]
        if missing:
            raise RuntimeError(
                f"the records at '{location}' state no data field for the declared "
                f"field(s) {', '.join(repr(name) for name in missing)}; they expose "
                f"{', '.join(sorted(map(repr, available)))}"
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
    return layout.format == SDF_FORMAT


def _property(table: AssetTable, name: str) -> str:
    layout = table.asset.layout
    if layout is None:
        return ""
    return str(layout.properties.get(name, ""))


def _member(table: AssetTable) -> str:
    return _property(table, "member")


def _location(table: AssetTable) -> str:
    layout = table.asset.layout
    if layout is None:
        raise ValueError("an sdf table requires a layout")
    member = layout.members.get(table.relation_name)
    if member is None:
        return str(layout.locator)
    return f"{str(layout.locator).rstrip('/')}/{member}"


def _extracted(archive: str, member: str) -> str:
    """Copy the named member of a zip archive to a scratch file and return its path."""
    directory = Path(mkdtemp(prefix="ekatlas-sdf-"))
    with ZipFile(archive) as bundle:
        names = bundle.namelist()
        chosen = member if member in names else next(
            (name for name in names if name.endswith(member)), ""
        )
        if not chosen:
            raise RuntimeError(
                f"the archive at '{archive}' has no member matching {member!r}; "
                f"it holds {', '.join(sorted(map(repr, names)))}"
            )
        target = directory / Path(chosen).name
        with bundle.open(chosen) as source, target.open("wb") as sink:
            copyfileobj(source, sink, 1024 * 1024)
    return str(target)


__all__ = [
    "SDF_FORMAT",
    "SDF_KIND",
    "SdfExecutor",
    "SdfPlanner",
    "record_rows",
]
