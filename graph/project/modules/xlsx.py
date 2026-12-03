"""Read a workbook's first sheet as a table, from the format's own structure.

A workbook is a zip holding shared strings and a sheet of cells; this decoder
reads those two members, resolves the shared strings, writes the sheet as a
delimited table with the declared column names, and lets the engine scan it. It
selects no rows, joins nothing and changes no value.
"""

from __future__ import annotations

import csv
from collections.abc import Sequence
from pathlib import Path
from shutil import copyfileobj
from tempfile import mkdtemp
from xml.etree import ElementTree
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

XLSX_KIND = InstructionKind("source_relation", "xlsx")
XLSX_FORMAT = "xlsx"
_NS = "{http://schemas.openxmlformats.org/spreadsheetml/2006/main}"


def _shared_strings(bundle: ZipFile) -> list[str]:
    try:
        document = ElementTree.fromstring(bundle.read("xl/sharedStrings.xml"))
    except KeyError:
        return []
    return [
        "".join(node.text or "" for node in entry.iter(_NS + "t"))
        for entry in document.iter(_NS + "si")
    ]


def _column(reference: str) -> int:
    letters = "".join(character for character in reference if character.isalpha())
    index = 0
    for letter in letters:
        index = index * 26 + (ord(letter.upper()) - ord("A") + 1)
    return index - 1


def sheet_rows(path: str, member: str = "xl/worksheets/sheet1.xml") -> list[list[str]]:
    """The sheet's rows, each padded to the widest row it holds."""
    with ZipFile(path) as bundle:
        strings = _shared_strings(bundle)
        document = ElementTree.fromstring(bundle.read(member))
    rows: list[list[str]] = []
    for entry in document.iter(_NS + "row"):
        cells: dict[int, str] = {}
        for cell in entry.iter(_NS + "c"):
            kind = cell.get("t")
            if kind == "inlineStr":
                value = "".join(node.text or "" for node in cell.iter(_NS + "t"))
            else:
                raw = cell.find(_NS + "v")
                text = "" if raw is None else (raw.text or "")
                if kind == "s" and text:
                    value = strings[int(text)]
                else:
                    value = text
            cells[_column(cell.get("r", "A1"))] = value
        if cells:
            width = max(cells) + 1
            rows.append([cells.get(index, "") for index in range(width)])
    return rows


def _normalised(name: str) -> str:
    runs: list[str] = []
    for character in name:
        if character.isalnum():
            runs.append(character.lower())
        elif runs and runs[-1] != "_":
            runs.append("_")
    return "".join(runs).strip("_")


class XlsxPlanner:
    """Plan one source step for each workbook table the graph reads."""

    component_id = "xlsx"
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
                    XLSX_KIND,
                    {
                        "relation": table.relation,
                        "location": _location(table),
                        "member": _member(table),
                        "sheet": _sheet(table),
                        "skip": _skip(table),
                        "columns": [column.name for column in table.columns],
                    },
                ),
            )
            for table in asset_tables(model)
            if _handles(table)
        )


class XlsxExecutor:
    """Write the sheet as a table and expose its declared columns."""

    kinds = (XLSX_KIND,)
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
        if member:
            location = _extracted(location, member)
        declared = payload["columns"]
        if not isinstance(declared, list):
            raise ValueError("an xlsx step requires a column list")
        columns = [str(column) for column in declared]

        rows = sheet_rows(location, str(payload.get("sheet") or _DEFAULT_SHEET))
        if not rows:
            raise RuntimeError(f"the workbook at '{location}' holds no rows")
        # A sheet may state preamble rows above its header; the declared skip
        # names the header row's offset so the fields are read from it.
        skip = int(str(payload.get("skip") or "0") or 0)
        header = [_normalised(cell) for cell in rows[skip]]
        destination = Path(mkdtemp(prefix="ekatlas-xlsx-")) / "sheet.csv"
        with destination.open("w", newline="", encoding="utf-8") as sink:
            writer = csv.writer(sink)
            writer.writerow(header)
            for row in rows[skip + 1:]:
                # A later row may hold more or fewer cells than the header; the
                # schema is the header, so each row is fitted to it.
                writer.writerow((row + [""] * len(header))[: len(header)])

        relations = context.resources.get(DuckDbService).relations
        scan = f"read_csv('{str(destination).replace(chr(39), chr(39) * 2)}', header = true)"
        available = {
            str(entry[0])
            for entry in relations.query(f"DESCRIBE SELECT * FROM {scan}").fetchall()
        }
        missing = [column for column in columns if column not in available]
        if missing:
            raise RuntimeError(
                f"the workbook at '{location}' has no column for the declared "
                f"field(s) {', '.join(repr(name) for name in missing)}; it exposes "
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
    return layout.format == XLSX_FORMAT


_DEFAULT_SHEET = "xl/worksheets/sheet1.xml"


def _sheet(table: AssetTable) -> str:
    layout = table.asset.layout
    if layout is None:
        return _DEFAULT_SHEET
    declared = layout.properties.get("sheet")
    return _DEFAULT_SHEET if declared is None else str(declared)


def _skip(table: AssetTable) -> str:
    layout = table.asset.layout
    if layout is None:
        return "0"
    declared = layout.properties.get("skip")
    return "0" if declared is None else str(declared)


def _location(table: AssetTable) -> str:
    layout = table.asset.layout
    if layout is None:
        raise ValueError("an xlsx table requires a layout")
    member = layout.members.get(table.relation_name)
    if member is None:
        return str(layout.locator)
    return f"{str(layout.locator).rstrip('/')}/{member}"


def _member(table: AssetTable) -> str:
    layout = table.asset.layout
    if layout is None:
        return ""
    return str(layout.properties.get("member", ""))


def _extracted(archive: str, member: str) -> str:
    """Copy the named member of a zip archive to a scratch file and return its path.

    A resource may ship its workbook inside a zip; the named member is matched
    exactly, or by suffix when the archive names its member with a version the
    declaration does not pin.
    """
    directory = Path(mkdtemp(prefix="ekatlas-xlsx-"))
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
    "XLSX_FORMAT",
    "XLSX_KIND",
    "XlsxExecutor",
    "XlsxPlanner",
    "sheet_rows",
]
