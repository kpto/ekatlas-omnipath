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
    """Read the attribute pairlist that follows an object's payload."""
    found: dict[str, object] = {}
    while True:
        flags = reader.integer()
        kind = flags & 0xFF
        if kind == NILVALUE_SXP:
            return found
        if kind not in (LISTSXP, ATTRLISTSXP):
            raise ValueError(f"unexpected attribute node type {kind}")
        tag = _read_object(reader)
        value = _read_object(reader)
        if isinstance(tag, str):
            found[tag] = value


# R's reference table holds every object it may later refer to by index: a
# vector, a string, a string vector, a pairlist and a symbol are all registered
# as they are created, before their elements are read. A reader that registers
# only some of them resolves an index to the wrong object.
REGISTERED_KINDS = (
    CHARSXP,
    STRSXP,
    VECSXP,
    LISTSXP,
    ATTRLISTSXP,
    LANGSXP,
    SYMSXP,
    EXPRSXP,
)


def _register(reader: _Reader, kind: int, value: object) -> object:
    if kind in REGISTERED_KINDS:
        reader.refs.append(value)
    return value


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
    if kind in (LISTSXP, ATTRLISTSXP):
        node: dict[str, object] = {}
        _register(reader, kind, node)
        while True:
            tag = _read_object(reader) if flags & HAS_TAG else None
            value = _read_object(reader)
            if isinstance(tag, str):
                node[tag] = value
            if flags & HAS_ATTR:
                _attributes(reader)
            flags = reader.integer()
            sub = flags & 0xFF
            if sub == NILVALUE_SXP:
                return node
            if sub not in (LISTSXP, ATTRLISTSXP):
                raise ValueError(f"unexpected pairlist node type {sub}")
    if kind in (LGLSXP, INTSXP):
        length = reader.integer()
        return _register(reader, kind, [reader.integer() for _ in range(length)])
    if kind == REALSXP:
        length = reader.integer()
        return _register(reader, kind, [reader.double() for _ in range(length)])
    if kind == RAWSXP:
        length = reader.integer()
        return _register(reader, kind, list(reader.chunk(length)))
    if kind == STRSXP:
        length = reader.integer()
        items: list[object] = []
        _register(reader, kind, items)
        for _ in range(length):
            items.append(_read_object(reader))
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
    reader = _Reader(_container(path))
    magic = reader.chunk(5)
    if magic in (b"RDX3\n", b"RDX2\n"):
        if reader.chunk(2) != b"X\n":
            raise ValueError("the file is not in the XDR serialisation")
    elif magic[:2] == b"X\n":
        # A single saved object states no workspace magic; the header began at
        # the first byte, which has already been read.
        reader.position = 2
    else:
        raise ValueError(f"not an R data file: header {magic!r}")
    version = reader.integer()
    reader.integer()
    reader.integer()
    if version >= 3:
        # The native encoding the writer used, as a length-prefixed string.
        reader.chunk(reader.integer())

    value = _read_object(reader)
    # A saved workspace is a pairlist of name to object; the table is the one
    # object it binds.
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
            columns.append(inner if isinstance(inner, list) else [])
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
        names, rows = data_frame(
            location,
            declared_object,
            int(declared_position) if declared_position else None,
        )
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
]


def _property(table: AssetTable, name: str) -> str:
    layout = table.asset.layout
    if layout is None:
        return ""
    return str(layout.properties.get(name, ""))
