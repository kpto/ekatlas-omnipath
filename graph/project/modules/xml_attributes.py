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
import fnmatch
import gzip
import lzma
import re
from collections.abc import Sequence
from dataclasses import dataclass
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

from project.modules.cache import cached_output, materialise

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


@dataclass(frozen=True, slots=True)
class _Child:
    """One declared descendant value: its column name, path and attribute."""

    name: str
    path: str
    attribute: str | None


def _local(tag: str) -> str:
    """The element name without any namespace prefix."""
    return tag.rsplit("}", 1)[-1]


def _attribute(node, name: str) -> str:
    """The attribute the declared name selects, by its local name.

    A document may state an attribute in a namespace, as RDF states ``rdf:ID``
    and ``rdf:resource``; the declared name matches the attribute's local name,
    so a source's reference attributes are readable without naming the namespace.
    """
    value = node.get(name)
    if value is not None:
        return value
    for key, candidate in node.attrib.items():
        if key.rsplit("}", 1)[-1] == name:
            return candidate
    return ""


def _resolve(node, path: str):
    """Follow a relative path of element names, one level per segment.

    A segment may carry a one-based position, as ``participant[1]``, to select
    that occurrence among its siblings rather than the first the walk reaches.
    """
    current = [node]
    for segment in path.split("/"):
        segment = segment.strip()
        if not segment:
            continue
        name, _, position = segment.partition("[")
        index = int(position.rstrip("]")) if position else None
        following = []
        for entry in current:
            matches = [child for child in entry if _local(child.tag) == name]
            if index is not None:
                if 1 <= index <= len(matches):
                    following.append(matches[index - 1])
            else:
                following.extend(matches)
        if not following:
            return None
        current = following
    return current[0]


def _child_value(node, child: _Child) -> str:
    """The text or attribute the declared descendant states, or empty."""
    found = _resolve(node, child.path)
    if found is None:
        return ""
    if child.attribute is None:
        return found.text or ""
    return _attribute(found, child.attribute)


def _child_tokens(spec: str) -> list[_Child]:
    """Parse the declared descendant list.

    Each token is ``[column=]path[@attribute]``: a path of element names, with a
    one-based position allowed per segment; ``@attribute`` reads an attribute and
    its absence reads the element's text; ``column=`` names the output column and
    its absence derives one from the path. A legacy ``child:attribute`` token is
    still read, so a document that states a reference in a child element works.
    """
    tokens: list[_Child] = []
    for part in spec.split(","):
        part = part.strip()
        if not part:
            continue
        column = ""
        if "=" in part:
            head, remainder = part.split("=", 1)
            if head.strip() and not any(mark in head for mark in "/@:"):
                column, part = head.strip(), remainder.strip()
        if "@" in part:
            path, attribute = part.rsplit("@", 1)
        elif ":" in part:
            path, attribute = part.split(":", 1)
        else:
            path, attribute = part, None
        path = path.strip()
        attribute = attribute.strip() if attribute is not None else None
        tokens.append(
            _Child(column or re.sub(r"[^0-9A-Za-z_]", "_", path), path, attribute)
        )
    return tokens


def attribute_rows(
    path: str,
    element: str,
    attributes: Sequence[str],
    children: Sequence[_Child] = (),
    *,
    source_file: str = "",
    context: str = "",
) -> list[list[str]]:
    """The declared attributes of every occurrence of one element, in order.

    ``children`` names descendant values to read from each occurrence: an
    attribute of a nested element, or an element's text. ``context`` names an
    ancestor element whose one-based occurrence within the file is prepended, so
    a document whose local identifiers reset inside each occurrence still reads;
    ``source_file`` prepends the member a row came from. Only the selected
    element is cleared, so its descendants are still present when it ends.
    """
    rows: list[list[str]] = []
    ordinal = 0
    with _open(path) as stream:
        for event, node in ElementTree.iterparse(stream, events=("start", "end")):
            tag = _local(node.tag)
            if context and event == "start" and tag == context:
                ordinal += 1
            if event != "end" or tag != element:
                continue
            row: list[str] = []
            if source_file:
                row.append(source_file)
            if context:
                row.append(str(ordinal))
            row.extend(_attribute(node, name) for name in attributes)
            row.extend(_child_value(node, child) for child in children)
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
                        "context": _property(table, "context"),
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
        element = str(payload.get("element") or "").strip()
        attributes = [
            part.strip()
            for part in str(payload.get("attributes") or "").split(",")
            if part.strip()
        ]
        tokens = _child_tokens(str(payload.get("children") or ""))
        context_element = str(payload.get("context") or "").strip()
        declared = payload["columns"]
        if not isinstance(declared, list):
            raise ValueError("an xml step requires a column list")
        columns = [str(column) for column in declared]
        if not element:
            raise ValueError("an xml step requires an element")

        wildcard = any(mark in member for mark in "*?[")
        header = (
            (["source_file"] if wildcard else [])
            + ([context_element] if context_element else [])
            + list(attributes)
            + [token.name for token in tokens]
        )
        # The decode is cached by the input's version and the decode options, so a
        # large document is extracted and parsed once, not on every build.
        destination = cached_output(
            "xml_attributes",
            location,
            member,
            element,
            context_element,
            str(payload.get("children") or ""),
            ",".join(attributes),
            *columns,
        )

        def decode(target: Path) -> None:
            if member:
                extracts = _extracted_many(location, member)
                if not extracts:
                    raise RuntimeError(
                        f"the archive at '{location}' has no member matching "
                        f"{member!r}"
                    )
            else:
                extracts = [("", location)]
            rows: list[list[str]] = []
            for basename, source in extracts:
                rows.extend(
                    attribute_rows(
                        source,
                        element,
                        attributes,
                        tokens,
                        source_file=basename if wildcard else "",
                        context=context_element,
                    )
                )
            if not rows:
                raise RuntimeError(
                    f"the document at '{location}' states no '{element}' element"
                )
            with target.open("w", newline="", encoding="utf-8") as sink:
                writer = csv.writer(sink, delimiter="\t")
                writer.writerow(header)
                writer.writerows(rows)

        materialise(destination, decode)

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


def _extracted_many(archive: str, member: str) -> list[tuple[str, str]]:
    """Copy matching members of a zip archive to scratch files.

    ``member`` may be an exact member name, a suffix, or a glob such as
    ``PSI-MI/*.xml``. Each result pairs the member's base name with the copied
    file, so a caller reading several members can name the one a row came from.
    """
    directory = Path(mkdtemp(prefix="ekatlas-xml-"))
    with ZipFile(archive) as bundle:
        names = bundle.namelist()
        if any(mark in member for mark in "*?["):
            chosen = sorted(name for name in names if fnmatch.fnmatch(name, member))
        else:
            chosen = sorted(
                name for name in names if name == member or name.endswith(member)
            )
        extracted: list[tuple[str, str]] = []
        for name in chosen:
            target = directory / Path(name).name
            with bundle.open(name) as source, target.open("wb") as sink:
                copyfileobj(source, sink, 1024 * 1024)
            extracted.append((Path(name).name, str(target)))
    return extracted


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
