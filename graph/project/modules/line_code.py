"""Read a flat file whose records are blocks of code-labelled lines.

Some resources state a record as a block of lines, each beginning with a short
code that names the field and continuing with the value, the blocks separated by a
terminator line such as ``//``. This decoder reads one row per block, taking each
declared column from the lines whose code matches the column's name (case-folded),
joining a code that repeats with a separator. It reads no other structure, selects
no record and changes no value.
"""

from __future__ import annotations

import bz2
import csv
import gzip
import lzma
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

LINE_CODE_KIND = InstructionKind("source_relation", "line_code")
LINE_CODE_FORMAT = "line_code"


def _opened(path: str, member: str = "") -> list[str]:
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
        return gzip.decompress(raw).decode("utf-8", "replace").splitlines(True)
    if raw[:3] == b"BZh":
        return bz2.decompress(raw).decode("utf-8", "replace").splitlines(True)
    if raw[:6] == b"\xfd7zXZ\x00":
        return lzma.decompress(raw).decode("utf-8", "replace").splitlines(True)
    return raw.decode("utf-8", "replace").splitlines(True)


def record_rows(
    path: str,
    codes: Sequence[str],
    record_end: str,
    code_width: int,
    separator: str,
    member: str = "",
) -> list[list[str]]:
    """One row per block, each declared column from the lines its code names."""
    rows: list[list[str]] = []
    current: dict[str, list[str]] = {code: [] for code in codes}

    def flush() -> None:
        nonlocal current
        if any(current[code] for code in codes):
            rows.append([separator.join(current[code]) for code in codes])
        current = {code: [] for code in codes}

    for line in _opened(path, member):
        stripped = line.rstrip("\n")
        if stripped.strip() == record_end:
            flush()
            continue
        if len(stripped) < code_width:
            continue
        code = stripped[:code_width].strip().lower()
        if code in current:
            current[code].append(stripped[code_width:].strip())
    flush()
    return rows


class LineCodePlanner:
    """Plan one source step for each line-code table the graph reads."""

    component_id = "line_code"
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
                    LINE_CODE_KIND,
                    {
                        "relation": table.relation,
                        "location": _location(table),
                        "member": _property(table, "member"),
                        "record_end": _property(table, "record_end") or "//",
                        "code_width": _property(table, "code_width") or "2",
                        "separator": _property(table, "separator") or "; ",
                        "columns": [column.name for column in table.columns],
                    },
                ),
            )
            for table in asset_tables(model)
            if _handles(table)
        )


class LineCodeExecutor:
    """Write each block as one row under the declared columns."""

    kinds = (LINE_CODE_KIND,)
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
        if not isinstance(declared, list) or not declared:
            raise ValueError("a line-code step requires a column list")
        columns = [str(column) for column in declared]
        record_end = str(payload.get("record_end") or "//")
        code_width = int(str(payload.get("code_width") or "2"))
        separator = str(payload.get("separator") or "; ")

        destination = cached_output(
            "line_code",
            location,
            str(payload.get("member") or ""),
            record_end,
            str(code_width),
            separator,
            *columns,
        )

        def decode(target: Path) -> None:
            rows = record_rows(
                location,
                columns,
                record_end,
                code_width,
                separator,
                str(payload.get("member") or ""),
            )
            if not rows:
                raise RuntimeError(f"the file at '{location}' states no record")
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
    return layout.format == LINE_CODE_FORMAT


def _property(table: AssetTable, name: str) -> str:
    layout = table.asset.layout
    if layout is None:
        return ""
    return str(layout.properties.get(name, ""))


def _location(table: AssetTable) -> str:
    layout = table.asset.layout
    if layout is None:
        raise ValueError("a line-code table requires a layout")
    member = layout.members.get(table.relation_name)
    if member is None:
        return str(layout.locator)
    return f"{str(layout.locator).rstrip('/')}/{member}"


__all__ = [
    "LINE_CODE_FORMAT",
    "LINE_CODE_KIND",
    "LineCodeExecutor",
    "LineCodePlanner",
    "record_rows",
]
