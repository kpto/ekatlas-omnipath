"""Read an R data file's data frame as a table.

An R data file is a compressed container around one serialised object. This
decoder sniffs the container (gzip, bzip2, xz or plain), reads the serialisation
header and the object tree the standard defines, and reassembles a data frame -
a named list whose columns are atomic vectors - as rows. It selects no row,
joins nothing and changes no value.
"""

from __future__ import annotations

import bz2
import csv
import gzip
import lzma
from collections.abc import Sequence
from dataclasses import dataclass, field
from pathlib import Path
from struct import unpack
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

RDATA_KIND = InstructionKind("source_relation", "rdata")
RDATA_FORMAT = "rdata"

NILSXP = 0
SYMSXP = 1
LISTSXP = 2
CHARSXP = 9
LGLSXP = 10
INTSXP = 13
REALSXP = 14
STRSXP = 16
VECSXP = 19
EXPRSXP = 20
RAWSXP = 24
LANGSXP = 6
REFSXP = 255
NILVALUE_SXP = 254
GLOBALENV_SXP = 253
UNBOUNDVALUE_SXP = 252
MISSINGARG_SXP = 251
BASENAMESPACE_SXP = 250
EMPTYENV_SXP = 242
BASEENV_SXP = 241
ATTRLANGSXP = 240
ATTRLISTSXP = 239

HAS_ATTR = 1 << 9
HAS_TAG = 1 << 10


def _container(path: str) -> bytes:
    raw = Path(path).read_bytes()
    if raw[:2] == b"\x1f\x8b":
        return gzip.decompress(raw)
    if raw[:3] == b"BZh":
        return bz2.decompress(raw)
    if raw[:6] == b"\xfd7zXZ\x00":
        return lzma.decompress(raw)
    return raw


@dataclass
class _Reader:
    data: bytes
    position: int = 0
    refs: list[object] = field(default_factory=list)

    def integer(self) -> int:
        value = unpack(">i", self.data[self.position : self.position + 4])[0]
        self.position += 4
        return value

    def double(self) -> float:
        value = unpack(">d", self.data[self.position : self.position + 8])[0]
        self.position += 8
        return value

    def chunk(self, size: int) -> bytes:
        value = self.data[self.position : self.position + size]
        self.position += size
        return value

    def text(self) -> str:
        size = self.integer()
        if size == -1:
            return ""
        return self.chunk(size).decode("utf-8", "replace")


def _attributes(reader: _Reader) -> dict[str, object]:
    """Read the attribute pairlist that follows an object's payload.

    A pairlist cell states its own attributes first, then its tag and its value;
    the cells carry no reference-table entry.
    """
    found: dict[str, object] = {}
    while True:
        flags = reader.integer()
        kind = flags & 0xFF
        if kind == NILVALUE_SXP:
            return found
        if kind not in (LISTSXP, ATTRLISTSXP):
            raise ValueError(f"unexpected attribute node type {kind}")
        if flags & HAS_ATTR:
            _attributes(reader)
        tag = _read_object(reader)
        value = _read_object(reader)
        if isinstance(tag, str):
            found[tag] = value


# R's reference table holds only the objects it may later refer to by index, and
# the writer enters only a symbol, an environment, an external pointer, a weak
# reference or a persistent object. A vector, a string, a string vector and a
# pairlist are not entered, so a reader that registers them resolves a later index
# to the wrong object.
REGISTERED_KINDS = (SYMSXP,)


def _register(reader: _Reader, kind: int, value: object) -> object:
    if kind in REGISTERED_KINDS:
        reader.refs.append(value)
    return value


def _atomic(reader: _Reader, kind: int, items: list, flags: int) -> object:
    """A registered atomic vector, with its attribute pairlist read if it states one.

    A matrix is a vector that states ``dim``; the attributes must be consumed in
    step with the stream, or a later object misaligns.
    """
    _register(reader, kind, items)
    attributes = _attributes(reader) if flags & HAS_ATTR else {}
    if attributes:
        return {"__items__": items, "__attrs__": attributes}
    return items


def _read_object(reader: _Reader) -> object:
    flags = reader.integer()
    kind = flags & 0xFF

    if kind == NILVALUE_SXP:
        return None
    if kind in (GLOBALENV_SXP, EMPTYENV_SXP, BASEENV_SXP, BASENAMESPACE_SXP):
        return None
    if kind in (UNBOUNDVALUE_SXP, MISSINGARG_SXP):
        return None
    if kind == REFSXP:
        index = (flags >> 8) & 0xFFFF
        return reader.refs[index - 1]
    if kind == SYMSXP:
        return _register(reader, kind, _read_object(reader))
    if kind == CHARSXP:
        return _register(reader, kind, reader.text())
    if kind in (LISTSXP, ATTRLISTSXP, LANGSXP):
        node: dict[str, object] = {}
        while True:
            # A pairlist cell states its own attributes first, then its tag and
            # its value; the cells carry no reference-table entry.
            if flags & HAS_ATTR:
                _attributes(reader)
            tag = _read_object(reader) if flags & HAS_TAG else None
            value = _read_object(reader)
            if isinstance(tag, str):
                node[tag] = value
            flags = reader.integer()
            sub = flags & 0xFF
            if sub == NILVALUE_SXP:
                return node
            if sub not in (LISTSXP, ATTRLISTSXP, LANGSXP):
                raise ValueError(f"unexpected pairlist node type {sub}")
    if kind in (LGLSXP, INTSXP):
        length = reader.integer()
        items = [reader.integer() for _ in range(length)]
        return _atomic(reader, kind, items, flags)
    if kind == REALSXP:
        length = reader.integer()
        items = [reader.double() for _ in range(length)]
        return _atomic(reader, kind, items, flags)
    if kind == RAWSXP:
        length = reader.integer()
        items = list(reader.chunk(length))
        return _atomic(reader, kind, items, flags)
    if kind == STRSXP:
        length = reader.integer()
        items = []
        _register(reader, kind, items)
        for _ in range(length):
            items.append(_read_object(reader))
        attributes = _attributes(reader) if flags & HAS_ATTR else {}
        if attributes:
            return {"__items__": items, "__attrs__": attributes}
        return items
    if kind in (VECSXP, EXPRSXP):
        length = reader.integer()
        items = []
        _register(reader, kind, items)
        for _ in range(length):
            items.append(_read_object(reader))
        attributes = _attributes(reader) if flags & HAS_ATTR else {}
        if attributes:
            return {"__items__": items, "__attrs__": attributes}
        return items
    raise ValueError(f"unreadable object type {kind}")


def _loaded(path: str, object_name: str = "", position: int | None = None) -> dict:
    """Read the file's object and select the named or positional table.

    Two containers reach R the same way: a saved workspace names itself with
    ``RDX2`` or ``RDX3`` before the serialisation header, and a single saved
    object states the header alone. A workspace written by R 3.5 or later also
    states the native encoding it used, as a length-prefixed string after the
    version numbers. A resource that saves several objects in one container is
    read by the object's name where it carries names, and otherwise by its
    declared position, which is the weaker statement.
    """
    reader = _Reader(_container(path))
    magic = reader.chunk(5)
    if magic in (b"RDX3\n", b"RDX2\n"):
        if reader.chunk(2) != b"X\n":
            raise ValueError("the file is not in the XDR serialisation")
    elif magic[:2] == b"X\n":
        reader.position = 2
    else:
        raise ValueError(f"not an R data file: header {magic!r}")
    version = reader.integer()
    reader.integer()
    reader.integer()
    if version >= 3:
        reader.chunk(reader.integer())

    value = _read_object(reader)
    while isinstance(value, dict) and "__items__" not in value:
        if len(value) != 1:
            raise ValueError("the file does not hold one object")
        value = next(iter(value.values()))
    if object_name:
        if not isinstance(value, dict) or "__items__" not in value:
            raise ValueError(
                f"the file holds no list of tables to name {object_name!r}"
            )
        attributes = value["__attrs__"]
        names = attributes.get("names") if isinstance(attributes, dict) else None
        if not isinstance(names, list) or object_name not in names:
            raise ValueError(
                f"the file holds no table named {object_name!r}; it names "
                f"{list(names) if isinstance(names, list) else 'none'}"
            )
        value = value["__items__"][names.index(object_name)]
    elif position is not None:
        items = value["__items__"] if isinstance(value, dict) else value
        if not isinstance(items, list) or position >= len(items):
            raise ValueError(f"the file holds no table at position {position}")
        value = items[position]
    if not isinstance(value, dict) or "__items__" not in value:
        raise ValueError("the file does not hold one named object")
    return value


def _cell(value: object) -> str:
    if isinstance(value, float):
        return "" if value != value else repr(value)
    if isinstance(value, int):
        return "" if value == -2147483648 else str(value)
    return "" if value is None else str(value)


def matrix_table(
    path: str, object_name: str = "", position: int | None = None
) -> tuple[list[str], list[list[str]]]:
    """The matrix the file holds, one row per cell, by its row and column names.

    A matrix is a vector that states ``dim`` and ``dimnames``; the graph reads it
    as one row per cell, naming the cell's row and column, so a consumer can read
    a weight a resource states for a row and column pair.
    """
    value = _loaded(path, object_name, position)
    items = value["__items__"]
    attrs = value.get("__attrs__") or {}
    dim = attrs.get("dim")
    if not isinstance(dim, list) or len(dim) != 2:
        raise ValueError("the object is not a two-dimensional matrix")
    row_count = int(dim[0])
    column_count = int(dim[1])
    dimnames = attrs.get("dimnames")
    dimnames = dimnames if isinstance(dimnames, list) else []
    row_names = (
        dimnames[0]
        if len(dimnames) > 0 and isinstance(dimnames[0], list)
        else [str(index + 1) for index in range(row_count)]
    )
    column_names = (
        dimnames[1]
        if len(dimnames) > 1 and isinstance(dimnames[1], list)
        else [str(index + 1) for index in range(column_count)]
    )
    rows: list[list[str]] = []
    for column in range(column_count):
        for row in range(row_count):
            index = row + column * row_count
            cell = items[index] if index < len(items) else None
            rows.append(
                [
                    _cell(row_names[row]) if row < len(row_names) else "",
                    _cell(column_names[column])
                    if column < len(column_names)
                    else "",
                    _cell(cell),
                ]
            )
    return ["row_name", "column_name", "value"], rows


def data_frame(
    path: str, object_name: str = "", position: int | None = None
) -> tuple[list[str], list[list[str]]]:
    """The data frame the file holds, as column names and rows.

    Two containers reach R the same way: a saved workspace names itself with
    ``RDX2`` or ``RDX3`` before the serialisation header, and a single saved
    object states the header alone. A workspace written by R 3.5 or later also
    states the native encoding it used, as a length-prefixed string after the
    version numbers.

    A resource that saves several tables in one object is read by the table's
    name where the object carries names, and otherwise by its declared position
    in the list, which is the weaker statement because a reordered file moves it.
    """
    value = _loaded(path, object_name, position)
    items = value["__items__"]
    attrs = value["__attrs__"]
    if not isinstance(items, list) or not isinstance(attrs, dict):
        raise ValueError("the object is not a named list")
    names = attrs.get("names")
    if not isinstance(names, list):
        raise ValueError("the object states no column names")

    columns: list[list[object]] = []
    for item in items:
        if isinstance(item, dict) and "__items__" in item:
            inner = item["__items__"]
            values: list[object] = inner if isinstance(inner, list) else []
            # A factor states its values as integer codes and its labels as the
            # `levels` attribute; the graph reads the label, not the code.
            item_attributes = item.get("__attrs__") or {}
            levels = item_attributes.get("levels")
            if isinstance(levels, list):
                resolved: list[object] = []
                for code in values:
                    if isinstance(code, int) and 1 <= code <= len(levels):
                        resolved.append(levels[code - 1])
                    else:
                        resolved.append("")
                values = resolved
            columns.append(values)
        elif isinstance(item, list):
            columns.append(item)
        else:
            columns.append([item])

    length = max((len(column) for column in columns), default=0)
    rows: list[list[str]] = []
    for index in range(length):
        row: list[str] = []
        for column in columns:
            value_at = column[index] if index < len(column) else ""
            if isinstance(value_at, float):
                row.append("" if value_at != value_at else repr(value_at))
            elif isinstance(value_at, int):
                row.append("" if value_at == -2147483648 else str(value_at))
            else:
                row.append(str(value_at) if value_at is not None else "")
        rows.append(row)
    return [str(name) for name in names], rows


def _vector_values(item: object) -> list[object]:
    """The values one element states, resolving a factor's labels for its codes."""
    if isinstance(item, dict) and "__items__" in item:
        values = item["__items__"]
        values = values if isinstance(values, list) else [values]
        levels = (item.get("__attrs__") or {}).get("levels")
        if isinstance(levels, list):
            resolved: list[object] = []
            for code in values:
                if isinstance(code, int) and 1 <= code <= len(levels):
                    resolved.append(levels[code - 1])
                else:
                    resolved.append("")
            return resolved
        return values
    if isinstance(item, list):
        return item
    return [item]


def frames_table(
    path: str, object_name: str = "", position: int | None = None
) -> tuple[list[str], list[list[str]]]:
    """The named collection the file holds, one row per named element.

    A resource saves a collection as a named list whose elements are themselves
    named lists of vectors: one element per interaction, stating the molecules and
    categories the resource records for it. An element's vector holds several
    values; the graph joins them with a semicolon so a table cell can carry them,
    and a later relation takes them apart. The grain is one row per named element.
    """
    value = _loaded(path, object_name, position)
    items = value["__items__"]
    attrs = value.get("__attrs__") or {}
    names = attrs.get("names")
    if not isinstance(items, list) or not isinstance(names, list):
        raise ValueError("the object is not a named list of named lists")

    header: list[str] = []
    prepared: list[tuple[str, dict[str, str]]] = []
    for name, element in zip(names, items):
        if not isinstance(element, dict) or "__items__" not in element:
            raise ValueError("the object holds an element that is not a named list")
        element_names = (element.get("__attrs__") or {}).get("names")
        columns = element["__items__"]
        if not isinstance(element_names, list) or not isinstance(columns, list):
            raise ValueError("the object holds an element with no names")
        cells: dict[str, str] = {}
        for column_name, column in zip(element_names, columns):
            key = _normalised(str(column_name))
            if key not in header:
                header.append(key)
            cells[key] = ";".join(_cell(part) for part in _vector_values(column))
        prepared.append((str(name), cells))

    rows: list[list[str]] = [
        [name] + [cells.get(column, "") for column in header]
        for name, cells in prepared
    ]
    return ["frame"] + header, rows


def _normalised(name: str) -> str:
    runs: list[str] = []
    for character in name:
        if character.isalnum():
            runs.append(character.lower())
        elif runs and runs[-1] != "_":
            runs.append("_")
    return "".join(runs).strip("_")


class RdataPlanner:
    """Plan one source step for each R data table the graph reads."""

    component_id = "rdata"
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
                    RDATA_KIND,
                    {
                        "relation": table.relation,
                        "location": _location(table),
                        "object": _property(table, "object"),
                        "position": _property(table, "position"),
                        "matrix": _property(table, "matrix"),
                        "frames": _property(table, "frames"),
                        "where": _property(table, "where"),
                        "all_varchar": _property(table, "all_varchar"),
                        "columns": [column.name for column in table.columns],
                    },
                ),
            )
            for table in asset_tables(model)
            if _handles(table)
        )


class RdataExecutor:
    """Write the data frame as a table and expose the declared columns."""

    kinds = (RDATA_KIND,)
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
            raise ValueError("an rdata step requires a column list")
        columns = [str(column) for column in declared]

        declared_object = str(payload.get("object") or "").strip()
        declared_position = str(payload.get("position") or "").strip()
        position = int(declared_position) if declared_position else None
        if str(payload.get("matrix") or "").strip().lower() in ("1", "true", "yes"):
            names, rows = matrix_table(location, declared_object, position)
        elif str(payload.get("frames") or "").strip().lower() in ("1", "true", "yes"):
            names, rows = frames_table(location, declared_object, position)
        else:
            names, rows = data_frame(location, declared_object, position)
        by_name = {_normalised(name): name for name in names}
        picked: list[int] = []
        missing: list[str] = []
        for column in columns:
            source = by_name.get(column)
            if source is None:
                missing.append(column)
            else:
                picked.append(names.index(source))
        if missing:
            raise RuntimeError(
                f"the R data file at '{location}' has no column for the declared "
                f"field(s) {', '.join(repr(name) for name in missing)}; it exposes "
                f"{', '.join(sorted(map(repr, names)))}"
            )

        destination = Path(mkdtemp(prefix="ekatlas-rdata-")) / "frame.tsv"
        with destination.open("w", newline="", encoding="utf-8") as sink:
            writer = csv.writer(sink, delimiter="\t")
            writer.writerow(columns)
            for row in rows:
                writer.writerow([row[index] for index in picked])

        relations = context.resources.get(DuckDbService).relations
        escaped = str(destination).replace("'", "''")
        option = ", all_varchar = true" if str(payload.get("all_varchar") or "").strip().lower() in ("1", "true", "yes") else ""
        scan = f"read_csv('{escaped}', delim='\\t', header = true{option})"
        select = ", ".join(f'"{column}"' for column in columns)
        query = f"SELECT {select} FROM {scan}"
        # A declared row predicate restricts the rows the asset reads, the same
        # way the delimited and ontology decoders allow one.
        predicate = str(payload.get("where") or "").strip()
        if predicate:
            query = f"SELECT * FROM ({query}) WHERE ({predicate})"
        relation = relations.view(str(payload["relation"]), query)
        return succeeded(context, relation)


def _handles(table: AssetTable) -> bool:
    layout = table.asset.layout
    if layout is None:
        return False
    return layout.format == RDATA_FORMAT


def _location(table: AssetTable) -> str:
    layout = table.asset.layout
    if layout is None:
        raise ValueError("an rdata table requires a layout")
    member = layout.members.get(table.relation_name)
    if member is None:
        return str(layout.locator)
    return f"{str(layout.locator).rstrip('/')}/{member}"


__all__ = [
    "RDATA_FORMAT",
    "RDATA_KIND",
    "RdataExecutor",
    "RdataPlanner",
    "data_frame",
    "frames_table",
    "matrix_table",
]


def _property(table: AssetTable, name: str) -> str:
    layout = table.asset.layout
    if layout is None:
        return ""
    return str(layout.properties.get(name, ""))
