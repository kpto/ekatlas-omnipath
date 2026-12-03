"""Read a legacy Excel workbook's sheet as a table, from the format's own bytes.

A legacy workbook is an OLE2 compound document holding a ``Workbook`` stream of
BIFF records; this decoder reads the compound container, assembles the shared
string table and the sheet's cell records, writes the sheet as a delimited table
with the declared column names, and lets the engine scan it. It selects no rows,
joins nothing and changes no value.
"""

from __future__ import annotations

import csv
import struct
from collections.abc import Sequence
from dataclasses import dataclass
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

XLS_KIND = InstructionKind("source_relation", "xls")
XLS_FORMAT = "xls"

_ENDOFCHAIN = 0xFFFFFFFE
_FREESECT = 0xFFFFFFFF
_DEFAULT_SHEET = "0"

# Record identifiers the reader understands.
_BOF = 0x0809
_EOF = 0x000A
_BOUNDSHEET = 0x0085
_CONTINUE = 0x003C
_SST = 0x00FC
_LABELSST = 0x00FD
_LABEL = 0x0204
_NUMBER = 0x0203
_RK = 0x027E
_MULRK = 0x00BD
_FORMULA = 0x0006
_STRING = 0x0207


@dataclass(frozen=True)
class _Entry:
    """One directory entry of an OLE2 compound document."""

    name: str
    kind: int
    start: int
    size: int


def _ole_streams(raw: bytes) -> dict[str, bytes]:
    """The named streams of an OLE2 compound document."""
    if raw[:8] != bytes.fromhex("d0cf11e0a1b11ae1"):
        raise ValueError("not an OLE2 compound document")
    sector = 1 << struct.unpack_from("<H", raw, 0x1E)[0]
    mini = 1 << struct.unpack_from("<H", raw, 0x20)[0]
    num_fat, = struct.unpack_from("<I", raw, 0x2C)
    dir_start, = struct.unpack_from("<I", raw, 0x30)
    mini_cutoff, = struct.unpack_from("<I", raw, 0x38)
    mini_fat_start, = struct.unpack_from("<I", raw, 0x3C)
    difat_start, = struct.unpack_from("<I", raw, 0x44)

    def offset(number: int) -> int:
        return (number + 1) * sector

    difat = list(struct.unpack_from("<109I", raw, 0x4C))
    nxt = difat_start
    while nxt not in (_ENDOFCHAIN, _FREESECT) and nxt < len(raw):
        values = list(struct.unpack_from("<%dI" % (sector // 4), raw, offset(nxt)))
        difat += values[:-1]
        nxt = values[-1]
    difat = [s for s in difat[:num_fat] if s not in (_FREESECT, _ENDOFCHAIN)]

    fat: list[int] = []
    for s in difat:
        fat += list(struct.unpack_from("<%dI" % (sector // 4), raw, offset(s)))

    def chain(start: int) -> list[int]:
        out: list[int] = []
        current = start
        while current not in (_ENDOFCHAIN, _FREESECT) and current < len(fat):
            out.append(current)
            current = fat[current]
        return out

    def read_chain(start: int, size: int | None = None) -> bytes:
        blob = b"".join(raw[offset(s):offset(s) + sector] for s in chain(start))
        return blob[:size] if size is not None else blob

    directory = read_chain(dir_start)
    entries: list[_Entry] = []
    for index in range(0, len(directory), 128):
        entry = directory[index:index + 128]
        if len(entry) < 128:
            break
        length = struct.unpack_from("<H", entry, 64)[0]
        name = (
            entry[:length - 2].decode("utf-16-le", "replace") if length >= 2 else ""
        )
        kind = entry[66]
        start, = struct.unpack_from("<I", entry, 116)
        size, = struct.unpack_from("<I", entry, 120)
        entries.append(_Entry(name=name, kind=kind, start=start, size=size))

    mini_fat: list[int] = []
    for s in chain(mini_fat_start):
        mini_fat += list(struct.unpack_from("<%dI" % (sector // 4), raw, offset(s)))
    root = next(e for e in entries if e.kind == 5)
    mini_stream = read_chain(root.start, root.size)

    def mini_chain(start: int) -> list[int]:
        out: list[int] = []
        current = start
        while current not in (_ENDOFCHAIN, _FREESECT) and current < len(mini_fat):
            out.append(current)
            current = mini_fat[current]
        return out

    streams: dict[str, bytes] = {}
    for entry in entries:
        if entry.kind != 2:
            continue
        size = entry.size
        if size < mini_cutoff:
            blob = b"".join(
                mini_stream[s * mini:s * mini + mini] for s in mini_chain(entry.start)
            )
        else:
            blob = read_chain(entry.start)
        streams[entry.name] = blob[:size]
    return streams


def _records(workbook: bytes) -> list[tuple[int, bytes]]:
    """The BIFF records of a workbook stream, in order."""
    out: list[tuple[int, bytes]] = []
    position = 0
    while position + 4 <= len(workbook):
        number, length = struct.unpack_from("<HH", workbook, position)
        position += 4
        out.append((number, workbook[position:position + length]))
        position += length
    return out


def _sst(count: int, segments: list[bytes]) -> list[str]:
    """The shared string table, resolving strings split across records."""
    data = segments[0]
    index = 0
    position = 8
    size = len(data)
    strings: list[str] = []

    def next_segment() -> None:
        nonlocal index, data, size, position
        index += 1
        data = segments[index]
        size = len(data)
        position = 0

    while len(strings) < count:
        if position + 2 > size:
            next_segment()
        chars, = struct.unpack_from("<H", data, position)
        position += 2
        options = data[position]
        position += 1
        compressed = not (options & 0x01)
        runs = 0
        ext = 0
        if options & 0x08:
            runs, = struct.unpack_from("<H", data, position)
            position += 2
        if options & 0x04:
            ext, = struct.unpack_from("<I", data, position)
            position += 4
        pieces: list[bytes] = []
        needed = chars
        while needed > 0:
            if position >= size:
                next_segment()
                options = data[position]
                position += 1
                compressed = not (options & 0x01)
            available = size - position
            if compressed:
                take = min(needed, available)
                pieces.append(data[position:position + take])
                position += take
                needed -= take
            else:
                take = min(needed * 2, available)
                take -= take & 1
                pieces.append(data[position:position + take])
                position += take
                needed -= take // 2
        joined = b"".join(pieces)
        strings.append(
            joined.decode("latin-1") if compressed else joined.decode("utf-16-le", "replace")
        )
        skip = runs * 4 + ext
        while skip > 0:
            if position >= size:
                next_segment()
            take = min(skip, size - position)
            position += take
            skip -= take
    return strings


def _rk(value: bytes) -> str:
    flags = value[0]
    if flags & 0x02:
        number = value[0] | (value[1] << 8) | (value[2] << 16) | (value[3] << 24)
        if number & 0x80000000:
            number -= 0x100000000
        result = float(number >> 2)
        if flags & 0x01:
            result /= 100.0
    else:
        result = struct.unpack("<d", b"\x00\x00\x00\x00" + bytes(value[:4]))[0]
        if flags & 0x01:
            result /= 100.0
    return str(int(result)) if result == int(result) else repr(result)


def _unicode_string(data: bytes, position: int) -> str:
    length, = struct.unpack_from("<H", data, position)
    position += 2
    flags = data[position]
    position += 1
    if flags & 0x01:
        return data[position:position + length * 2].decode("utf-16-le", "replace")
    return data[position:position + length].decode("latin-1")


def sheet_names(path: str) -> list[str]:
    """The workbook's sheet names, in order."""
    workbook = _workbook(path)
    names: list[str] = []
    for number, body in _records(workbook):
        if number == _BOUNDSHEET:
            length = body[6]
            flags = body[7]
            raw = body[8:8 + (length * 2 if flags & 0x01 else length)]
            names.append(raw.decode("utf-16-le" if flags & 0x01 else "latin-1"))
    return names


def _workbook(path: str) -> bytes:
    raw = Path(path).read_bytes()
    streams = _ole_streams(raw)
    for name in ("Workbook", "Book"):
        if name in streams:
            return streams[name]
    raise ValueError(f"the file at '{path}' holds no workbook stream")


def sheet_rows(path: str, sheet: str, skip: int = 0) -> list[list[str]]:
    """The chosen sheet as rows, the first of them after ``skip`` rows."""
    workbook = _workbook(path)
    records = _records(workbook)
    sheets: list[tuple[int, str]] = []
    for number, body in records:
        if number == _BOUNDSHEET:
            position, = struct.unpack_from("<I", body, 0)
            length = body[6]
            flags = body[7]
            raw = body[8:8 + (length * 2 if flags & 0x01 else length)]
            sheets.append(
                (position, raw.decode("utf-16-le" if flags & 0x01 else "latin-1"))
            )
    wanted = sheet.strip()
    chosen = None
    if wanted.lstrip("-").isdigit():
        index = int(wanted)
        if 0 <= index < len(sheets):
            chosen = sheets[index]
    else:
        chosen = next((item for item in sheets if item[1] == wanted), None)
    if chosen is None:
        raise ValueError(
            f"the workbook at '{path}' holds no sheet {sheet!r}; it names "
            f"{', '.join(repr(name) for _, name in sheets)}"
        )
    start = chosen[0]

    strings: list[str] = []
    for index, (number, body) in enumerate(records):
        if number == _SST:
            count, = struct.unpack_from("<I", body, 4)
            segments = [body]
            step = index + 1
            while step < len(records) and records[step][0] == _CONTINUE:
                segments.append(records[step][1])
                step += 1
            strings = _sst(count, segments)
            break

    cells: dict[tuple[int, int], str] = {}
    pending: tuple[int, int] | None = None
    position = start
    while position + 4 <= len(workbook):
        number, length = struct.unpack_from("<HH", workbook, position)
        position += 4
        body = workbook[position:position + length]
        position += length
        if number == _EOF:
            break
        if number == _LABELSST:
            row, column = struct.unpack_from("<HH", body, 0)
            index, = struct.unpack_from("<I", body, 6)
            cells[(row, column)] = strings[index] if index < len(strings) else ""
        elif number == _NUMBER:
            row, column = struct.unpack_from("<HH", body, 0)
            value, = struct.unpack_from("<d", body, 6)
            cells[(row, column)] = str(int(value)) if value == int(value) else repr(value)
        elif number == _RK:
            row, column = struct.unpack_from("<HH", body, 0)
            cells[(row, column)] = _rk(body[6:10])
        elif number == _MULRK:
            row, = struct.unpack_from("<H", body, 0)
            first, = struct.unpack_from("<H", body, 2)
            span = (len(body) - 6) // 6
            for step in range(span):
                cells[(row, first + step)] = _rk(body[6 + step * 6:10 + step * 6])
        elif number == _LABEL:
            row, column = struct.unpack_from("<HH", body, 0)
            cells[(row, column)] = _unicode_string(body, 6)
        elif number == _FORMULA:
            row, column = struct.unpack_from("<HH", body, 0)
            result = body[6:14]
            if result[0:2] == b"\xff\xff":
                kind = result[6]
                if kind == 0:
                    pending = (row, column)
                elif kind == 1:
                    cells[(row, column)] = "TRUE" if result[2] else "FALSE"
            else:
                value, = struct.unpack("<d", result)
                cells[(row, column)] = (
                    str(int(value)) if value == int(value) else repr(value)
                )
        elif number == _STRING:
            if pending is not None:
                cells[pending] = _unicode_string(body, 0)
                pending = None

    if not cells:
        return []
    max_row = max(row for row, _ in cells)
    max_column = max(column for _, column in cells)
    grid = [["" for _ in range(max_column + 1)] for _ in range(max_row + 1)]
    for (row, column), value in cells.items():
        grid[row][column] = value
    return grid[skip:]


def _normalised(name: str) -> str:
    runs: list[str] = []
    for character in name:
        if character.isalnum():
            runs.append(character.lower())
        elif runs and runs[-1] != "_":
            runs.append("_")
    return "".join(runs).strip("_")


class XlsPlanner:
    """Plan one source step for each legacy workbook table the graph reads."""

    component_id = "xls"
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
                    XLS_KIND,
                    {
                        "relation": table.relation,
                        "location": _location(table),
                        "sheet": _property(table, "sheet") or _DEFAULT_SHEET,
                        "skip": _property(table, "skip") or "0",
                        "header_names": _property(table, "header_names"),
                        "where": _property(table, "where"),
                        "columns": [column.name for column in table.columns],
                    },
                ),
            )
            for table in asset_tables(model)
            if _handles(table)
        )


class XlsExecutor:
    """Write the sheet as a table and expose its declared columns."""

    kinds = (XLS_KIND,)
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
            raise ValueError("an xls step requires a column list")
        columns = [str(column) for column in declared]
        skip = int(str(payload.get("skip") or "0"))

        rows = sheet_rows(location, str(payload.get("sheet") or _DEFAULT_SHEET), skip)
        if not rows:
            raise RuntimeError(f"the workbook at '{location}' holds no rows")
        # A sheet whose own header row repeats a name or leaves one blank cannot
        # be read by name; a declared header replaces that row's names.
        provided = [
            name.strip()
            for name in str(payload.get("header_names") or "").split(",")
            if name.strip()
        ]
        if provided:
            header = provided
            data = rows
        else:
            header = [_normalised(cell) for cell in rows[0]]
            data = rows[1:]
        destination = Path(mkdtemp(prefix="ekatlas-xls-")) / "sheet.csv"
        with destination.open("w", newline="", encoding="utf-8") as sink:
            writer = csv.writer(sink)
            writer.writerow(header)
            for row in data:
                writer.writerow(row + [""] * (len(header) - len(row)))

        relations = context.resources.get(DuckDbService).relations
        escaped = str(destination).replace("'", "''")
        scan = f"read_csv('{escaped}', header = true)"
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
        query = f"SELECT {select} FROM {scan}"
        # A declared row predicate restricts the rows the asset reads, the same
        # way the delimited reader allows one.
        predicate = str(payload.get("where") or "").strip()
        if predicate:
            query = f"SELECT * FROM ({query}) WHERE ({predicate})"
        relation = relations.view(str(payload["relation"]), query)
        return succeeded(context, relation)


def _handles(table: AssetTable) -> bool:
    layout = table.asset.layout
    if layout is None:
        return False
    return layout.format == XLS_FORMAT


def _property(table: AssetTable, name: str) -> str:
    layout = table.asset.layout
    if layout is None:
        return ""
    return str(layout.properties.get(name, ""))


def _location(table: AssetTable) -> str:
    layout = table.asset.layout
    if layout is None:
        raise ValueError("an xls table requires a layout")
    member = layout.members.get(table.relation_name)
    if member is None:
        return str(layout.locator)
    return f"{str(layout.locator).rstrip('/')}/{member}"


__all__ = [
    "XLS_FORMAT",
    "XLS_KIND",
    "XlsExecutor",
    "XlsPlanner",
    "sheet_names",
    "sheet_rows",
]
