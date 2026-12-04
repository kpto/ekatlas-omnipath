"""Read a gene-set file's lines as a table, one row per set.

A gene-set file states one set per line: an identifier, a description and the
set's members, separated by tabs. The member count varies from line to line, so
the line cannot be read as fixed columns. This decoder writes the identifier and
the description as they are, and the members as one delimited text value in the
line's order, then lets the engine scan the table. It selects no set, expands no
member and changes no value.
"""

from __future__ import annotations

import csv
import gzip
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

GMT_KIND = InstructionKind("source_relation", "gmt")
GMT_FORMAT = "gmt"


def set_rows(path: str, member: str = "") -> list[tuple[str, str, str]]:
    """Each set's identifier, description and tab-joined members, in file order.

    When the file is a zip archive, ``member`` names the gene-set file inside it
    to read; its absence takes the first file with a ``.gmt`` name.
    """
    raw = Path(path).read_bytes()
    if raw[:2] == b"PK":
        with ZipFile(path) as bundle:
            names = [name for name in bundle.namelist() if not name.endswith("/")]
            chosen = member if member in names else next(
                (name for name in names if member and name.endswith(member)), ""
            )
            if not chosen:
                chosen = next(
                    (name for name in names if name.endswith(".gmt")),
                    names[0] if names else "",
                )
            if not chosen:
                raise RuntimeError(f"the archive at '{path}' holds no file")
            raw = bundle.read(chosen)
    if raw[:2] == b"\x1f\x8b":
        text = gzip.decompress(raw).decode("utf-8", "replace")
    else:
        text = raw.decode("utf-8", "replace")
    rows: list[tuple[str, str, str]] = []
    for line in text.splitlines():
        if not line:
            continue
        parts = line.split("\t")
        identifier = parts[0]
        description = parts[1] if len(parts) > 1 else ""
        members = "\t".join(parts[2:])
        rows.append((identifier, description, members))
    return rows


class GmtPlanner:
    """Plan one source step for each gene-set table the graph reads."""

    component_id = "gmt"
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
                    GMT_KIND,
                    {
                        "relation": table.relation,
                        "location": _location(table),
                        "member": _property(table, "member"),
                        "columns": [column.name for column in table.columns],
                    },
                ),
            )
            for table in asset_tables(model)
            if _handles(table)
        )


class GmtExecutor:
    """Write the gene-set lines as a table and expose the declared columns."""

    kinds = (GMT_KIND,)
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
            raise ValueError("a gmt step requires a column list")
        columns = [str(column) for column in declared]

        destination = cached_output(
            "gmt", location, str(payload.get("member") or ""), *columns
        )

        def decode(target: Path) -> None:
            rows = set_rows(location, str(payload.get("member") or ""))
            if not rows:
                raise RuntimeError(f"the gene-set file at '{location}' holds no set")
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
                f"the gene-set file at '{location}' has no column for the declared "
                f"field(s) {', '.join(repr(name) for name in missing)}; it exposes "
                f"{', '.join(sorted(map(repr, available)))}"
            )
        select = ", ".join(f'"{column}"' for column in columns)
        relation = relations.view(str(payload["relation"]), f"SELECT {select} FROM {scan}")
        return succeeded(context, relation)


def _handles(table: AssetTable) -> bool:
    layout = table.asset.layout
    if layout is None:
        return False
    return layout.format == GMT_FORMAT


def _property(table: AssetTable, name: str) -> str:
    layout = table.asset.layout
    if layout is None:
        return ""
    return str(layout.properties.get(name, ""))


def _location(table: AssetTable) -> str:
    layout = table.asset.layout
    if layout is None:
        raise ValueError("a gmt table requires a layout")
    member = layout.members.get(table.relation_name)
    if member is None:
        return str(layout.locator)
    return f"{str(layout.locator).rstrip('/')}/{member}"


__all__ = ["GMT_FORMAT", "GMT_KIND", "GmtExecutor", "GmtPlanner", "set_rows"]
