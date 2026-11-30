"""Read selected attributes of repeated elements as a table, from the XML structure.

An XML catalogue file states its records as repeated elements with their values in
attributes. This decoder selects one element name, reads the declared attributes
from each occurrence in document order, writes them as a delimited table with the
declared column names, and lets the engine scan it. It selects no element beyond
the declared one, joins nothing and changes no value.
"""

from __future__ import annotations

import bz2
import csv
import gzip
import lzma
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

XML_KIND = InstructionKind("source_relation", "xml_attributes")
XML_FORMAT = "xml_attributes"


def _open(path: str):
    """Open an XML file, sniffing the compression container from its bytes."""
    with open(path, "rb") as probe:
        magic = probe.read(6)
    if magic[:2] == b"\x1f\x8b":
        return gzip.open(path, "rb")
    if magic[:3] == b"BZh":
        return bz2.open(path, "rb")
    if magic[:6] == b"\xfd7zXZ\x00":
        return lzma.open(path, "rb")
    return open(path, "rb")


def attribute_rows(
    path: str,
    element: str,
    attributes: Sequence[str],
    children: Sequence[tuple[str, str]] = (),
) -> list[list[str]]:
    """The declared attributes of every occurrence of one element, in order.

    ``children`` names a child element and one of its attributes, e.g.
    ``("ProteinA", "ref")``, so a record that states a reference in a child
    element is read as one row. Only the declared element is cleared, so its
    children are still present when it ends.
    """
    rows: list[list[str]] = []
    with _open(path) as stream:
        for _, node in ElementTree.iterparse(stream, events=("end",)):
            if node.tag != element:
                continue
            row = [node.get(name, "") for name in attributes]
            for child, attribute in children:
                found = node.find(child)
                row.append("" if found is None else found.get(attribute, ""))
            rows.append(row)
            node.clear()
    return rows


class XmlAttributesPlanner:
    """Plan one source step for each XML attribute table the graph reads."""

    component_id = "xml_attributes"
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
                    XML_KIND,
                    {
                        "relation": table.relation,
                        "location": _location(table),
                        "element": _property(table, "element"),
                        "attributes": _property(table, "attributes"),
                        "children": _property(table, "children"),
                        "member": _property(table, "member"),
                        "columns": [column.name for column in table.columns],
                    },
                ),
            )
            for table in asset_tables(model)
            if _handles(table)
        )


class XmlAttributesExecutor:
    """Write the selected element's attributes as a table."""

    kinds = (XML_KIND,)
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
        element = str(payload.get("element") or "").strip()
        attributes = [
            part.strip()
            for part in str(payload.get("attributes") or "").split(",")
            if part.strip()
        ]
        declared = payload["columns"]
        if not isinstance(declared, list):
            raise ValueError("an xml step requires a column list")
        columns = [str(column) for column in declared]
        if not element or not attributes:
            raise ValueError("an xml step requires an element and its attributes")

        children = []
        for part in str(payload.get("children") or "").split(","):
            if ":" not in part:
                continue
            child, attribute = part.split(":", 1)
            children.append((child.strip(), attribute.strip()))
        rows = attribute_rows(location, element, attributes, tuple(children))
        if not rows:
            raise RuntimeError(
                f"the document at '{location}' states no '{element}' element"
            )
        destination = Path(mkdtemp(prefix="ekatlas-xml-")) / "attributes.tsv"
        with destination.open("w", newline="", encoding="utf-8") as sink:
            writer = csv.writer(sink, delimiter="\t")
            writer.writerow(
                list(attributes) + [child for child, _ in children]
            )
            writer.writerows(rows)

        relations = context.resources.get(DuckDbService).relations
        escaped = str(destination).replace("'", "''")
        scan = f"read_csv('{escaped}', delim='\\t', header = true, all_varchar = true)"
        available = {
            str(entry[0])
            for entry in relations.query(f"DESCRIBE SELECT * FROM {scan}").fetchall()
        }
        missing = [column for column in columns if column not in available]
        if missing:
            raise RuntimeError(
                f"the document at '{location}' has no attribute for the declared "
                f"field(s) {', '.join(repr(name) for name in missing)}; it exposes "
                f"{', '.join(sorted(map(repr, available)))}"
            )
        select = ", ".join(f'"{column}"' for column in columns)
        relation = relations.view(
            str(payload["relation"]), f"SELECT {select} FROM {scan}"
        )
        return succeeded(context, relation)


def _extracted(archive: str, member: str) -> str:
    """Copy one member of a zip archive to a scratch file and return its path."""
    directory = Path(mkdtemp(prefix="ekatlas-xml-"))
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


def _handles(table: AssetTable) -> bool:
    layout = table.asset.layout
    if layout is None:
        return False
    return layout.format == XML_FORMAT


def _property(table: AssetTable, name: str) -> str:
    layout = table.asset.layout
    if layout is None:
        return ""
    return str(layout.properties.get(name, ""))


def _location(table: AssetTable) -> str:
    layout = table.asset.layout
    if layout is None:
        raise ValueError("an xml table requires a layout")
    member = layout.members.get(table.relation_name)
    if member is None:
        return str(layout.locator)
    return f"{str(layout.locator).rstrip('/')}/{member}"


__all__ = [
    "XML_FORMAT",
    "XML_KIND",
    "XmlAttributesExecutor",
    "XmlAttributesPlanner",
    "attribute_rows",
]
