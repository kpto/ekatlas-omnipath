"""Read a domain-interaction flat file as a table.

A resource states domain-domain and domain-motif interactions in a block format:
an ``#=ID`` line names the domain pair, and each following ``#=3D`` line names a
structure and the two chains it was observed in, with the residue ranges, a score
and the interacting residue pairs. This decoder reads the data section, one row
per structure instance, taking the domain pair from the block's ``#=ID`` line and
the structure, chains, ranges and score from each ``#=3D`` line. It selects no
instance, resolves no accession and changes no value.
"""

from __future__ import annotations

import csv
import gzip
import re
from collections.abc import Iterator, Sequence
from pathlib import Path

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

THREE_DID_KIND = InstructionKind("source_relation", "three_did")
THREE_DID_FORMAT = "three_did"

_ACCESSION = re.compile(r"(PF[0-9]+(?:\.[0-9]+)?)")


def _stream(path: str):
    if path.endswith(".gz"):
        return gzip.open(path, "rt", encoding="utf-8", errors="replace")
    return open(path, encoding="utf-8", errors="replace")


def instance_rows(path: str) -> Iterator[tuple[str, ...]]:
    """Each structure instance and the domain pair it belongs to, in file order."""
    domain_a = domain_b = pfam_a = pfam_b = ""
    with _stream(path) as stream:
        for line in stream:
            if line.startswith("#=ID"):
                parts = line.rstrip("\n").split("\t")
                domain_a = parts[1] if len(parts) > 1 else ""
                domain_b = parts[2] if len(parts) > 2 else ""
                accs = _ACCESSION.findall(line)
                pfam_a = accs[0] if accs else ""
                pfam_b = accs[1] if len(accs) > 1 else ""
            elif line.startswith("#=3D"):
                parts = line.rstrip("\n").split("\t")
                pdb = parts[1] if len(parts) > 1 else ""
                chain_a, _, range_a = (parts[2] if len(parts) > 2 else "").partition(":")
                chain_b, _, range_b = (parts[3] if len(parts) > 3 else "").partition(":")
                score = parts[4] if len(parts) > 4 else ""
                yield (pdb, chain_a, range_a, chain_b, range_b, pfam_a, pfam_b, score)


class ThreeDidPlanner:
    """Plan one source step for each domain-interaction table the graph reads."""

    component_id = "three_did"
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
                    THREE_DID_KIND,
                    {
                        "relation": table.relation,
                        "location": _location(table),
                        "columns": [column.name for column in table.columns],
                    },
                ),
            )
            for table in asset_tables(model)
            if _handles(table)
        )


class ThreeDidExecutor:
    """Write the structure instances as a table and expose the declared columns."""

    kinds = (THREE_DID_KIND,)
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
            raise ValueError("a three_did step requires a column list")
        columns = [str(column) for column in declared]
        destination = cached_output("three_did", location, *columns)

        def decode(target: Path) -> None:
            written = 0
            with target.open("w", newline="", encoding="utf-8") as sink:
                writer = csv.writer(sink, delimiter="\t")
                writer.writerow(columns)
                for row in instance_rows(location):
                    writer.writerow(row)
                    written += 1
            if not written:
                raise RuntimeError(
                    f"the domain-interaction file at '{location}' states no instance"
                )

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
                f"the file at '{location}' has no column for the declared "
                f"field(s) {', '.join(repr(name) for name in missing)}"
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
    return layout.format == THREE_DID_FORMAT


def _location(table: AssetTable) -> str:
    layout = table.asset.layout
    if layout is None:
        raise ValueError("a three_did table requires a layout")
    member = layout.members.get(table.relation_name)
    if member is None:
        return str(layout.locator)
    return f"{str(layout.locator).rstrip('/')}/{member}"


__all__ = [
    "THREE_DID_FORMAT",
    "THREE_DID_KIND",
    "ThreeDidExecutor",
    "ThreeDidPlanner",
    "instance_rows",
]
