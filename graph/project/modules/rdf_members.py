"""Read the members a zip of RDF listings states, one listing per member file.

A resource can ship one RDF document per entity inside a zip, each file naming its
entity in its file name and stating its members as uniform resource identifiers.
This decoder reads one declared file suffix, takes each file's entity key from its
name, matches a declared name pattern once for the entity's name, and matches a
declared member pattern for each member, writing one row per entity and member. It
selects no member, resolves no identifier and changes no value.
"""

from __future__ import annotations

import csv
import re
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

RDF_MEMBERS_KIND = InstructionKind("source_relation", "rdf_members")
RDF_MEMBERS_FORMAT = "rdf_members"


def member_rows(
    archive: str,
    suffix: str,
    member_pattern: str,
    name_pattern: str = "",
) -> list[tuple[str, str, str]]:
    """Each member file's key, name and one row per member it matches.

    The key is the member file's base name without the declared suffix; the name
    is the one capture group of ``name_pattern`` on its first match, or empty when
    the pattern states none.
    """
    members = re.compile(member_pattern)
    namer = re.compile(name_pattern) if name_pattern else None
    rows: list[tuple[str, str, str]] = []
    with ZipFile(archive) as bundle:
        for entry in bundle.namelist():
            if entry.endswith("/") or not entry.endswith(suffix):
                continue
            key = Path(entry).name[: -len(suffix)]
            text = bundle.read(entry).decode("utf-8", "replace")
            name = ""
            if namer is not None:
                found = namer.search(text)
                if found and found.groups():
                    name = found.group(1)
            seen: set[str] = set()
            for match in members.finditer(text):
                value = match.group(1) if match.groups() else match.group(0)
                if value and value not in seen:
                    seen.add(value)
                    rows.append((key, name, value))
    return rows


class RdfMembersPlanner:
    """Plan one source step for each RDF-listing table the graph reads."""

    component_id = "rdf_members"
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
                    RDF_MEMBERS_KIND,
                    {
                        "relation": table.relation,
                        "location": _location(table),
                        "suffix": _property(table, "suffix"),
                        "member_pattern": _property(table, "member_pattern"),
                        "name_pattern": _property(table, "name_pattern"),
                        "where": _property(table, "where"),
                        "columns": [column.name for column in table.columns],
                    },
                ),
            )
            for table in asset_tables(model)
            if _handles(table)
        )


class RdfMembersExecutor:
    """Write the member listings as a table and expose the declared columns."""

    kinds = (RDF_MEMBERS_KIND,)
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
            raise ValueError("an rdf-members step requires a column list")
        columns = [str(column) for column in declared]
        if len(columns) != 3:
            raise ValueError("an rdf-members step requires three declared columns")
        destination = cached_output(
            "rdf_members",
            location,
            str(payload.get("suffix") or ""),
            str(payload.get("member_pattern") or ""),
            str(payload.get("name_pattern") or ""),
            *columns,
        )

        def decode(target: Path) -> None:
            rows = member_rows(
                location,
                str(payload.get("suffix") or ""),
                str(payload.get("member_pattern") or ""),
                str(payload.get("name_pattern") or ""),
            )
            if not rows:
                raise RuntimeError(
                    f"the archive at '{location}' states no member listing"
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


def _handles(table: AssetTable) -> bool:
    layout = table.asset.layout
    if layout is None:
        return False
    return layout.format == RDF_MEMBERS_FORMAT


def _property(table: AssetTable, name: str) -> str:
    layout = table.asset.layout
    if layout is None:
        return ""
    return str(layout.properties.get(name, ""))


def _location(table: AssetTable) -> str:
    layout = table.asset.layout
    if layout is None:
        raise ValueError("an rdf-members table requires a layout")
    member = layout.members.get(table.relation_name)
    if member is None:
        return str(layout.locator)
    return f"{str(layout.locator).rstrip('/')}/{member}"


__all__ = [
    "RDF_MEMBERS_FORMAT",
    "RDF_MEMBERS_KIND",
    "RdfMembersExecutor",
    "RdfMembersPlanner",
    "member_rows",
]
