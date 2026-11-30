"""Read the rows a declared SQL query returns from a SQLite database.

A catalogue file can be a database rather than a table. This decoder extracts the
declared database member (from a tar archive when the asset names one), runs the
declared query, writes the result as a delimited table with the query's own
column names, and lets the engine scan it. It changes no value and applies no
filter beyond the query the asset declares.

The extracted database is cached under the system temporary directory, keyed by
the archive's path and modification time, so repeated builds do not unpack it
again.
"""

from __future__ import annotations

import csv
import hashlib
import sqlite3
from collections.abc import Sequence
from pathlib import Path
from tarfile import open as open_tar
from tempfile import gettempdir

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

SQLITE_KIND = InstructionKind("source_relation", "sqlite_query")
SQLITE_FORMAT = "sqlite_query"


def _cache_key(archive: str, member: str) -> str:
    stat = Path(archive).stat()
    digest = hashlib.sha256(f"{archive}:{stat.st_mtime_ns}:{stat.st_size}:{member}".encode())
    return digest.hexdigest()[:16]


def database_path(archive: str, member: str = "") -> str:
    """Extract the declared member once and return the cached database path.

    The container may be a tar archive holding the database, or the database
    itself compressed with gzip.
    """
    cache = Path(gettempdir()) / "ekatlas-sqlite"
    cache.mkdir(parents=True, exist_ok=True)
    target = cache / f"{_cache_key(archive, member)}.db"
    if target.exists():
        return str(target)
    if not member:
        import gzip
        with gzip.open(archive, "rb") as source, target.open("wb") as sink:
            while True:
                chunk = source.read(1024 * 1024)
                if not chunk:
                    break
                sink.write(chunk)
        return str(target)
    with open_tar(archive) as bundle:
        names = [entry.name for entry in bundle.getmembers() if entry.isfile()]
        chosen = member if member in names else next(
            (name for name in names if name.endswith(member)), ""
        )
        if not chosen:
            raise RuntimeError(
                f"the archive at '{archive}' has no member matching {member!r}; "
                f"it holds {len(names)} files"
            )
        source = bundle.extractfile(chosen)
        if source is None:
            raise RuntimeError(f"the member {chosen!r} cannot be read")
        with target.open("wb") as sink:
            while True:
                chunk = source.read(1024 * 1024)
                if not chunk:
                    break
                sink.write(chunk)
    return str(target)


class SqliteQueryPlanner:
    """Plan one source step for each database table the graph reads."""

    component_id = "sqlite_query"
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
                    SQLITE_KIND,
                    {
                        "relation": table.relation,
                        "location": _location(table),
                        "member": _property(table, "member"),
                        "query": _property(table, "query"),
                        "columns": [column.name for column in table.columns],
                    },
                ),
            )
            for table in asset_tables(model)
            if _handles(table)
        )


class SqliteQueryExecutor:
    """Run the declared query and write its rows as a table."""

    kinds = (SQLITE_KIND,)
    resources = (DuckDbService,)

    def execute(
        self,
        context: ExecutionContext | DisruptedExecutionContext,
        instruction: Instruction,
    ) -> StepOutcome:
        if isinstance(context, DisruptedExecutionContext):
            return skipped(context)
        payload = instruction_payload(instruction)
        archive = str(payload["location"])
        member = str(payload.get("member") or "").strip()
        query = str(payload.get("query") or "").strip()
        declared = payload["columns"]
        if not isinstance(declared, list):
            raise ValueError("a sqlite step requires a column list")
        columns = [str(column) for column in declared]
        if not member or not query:
            raise ValueError("a sqlite step requires a member and a query")

        path = database_path(archive, member)
        connection = sqlite3.connect(f"file:{path}?mode=ro", uri=True)
        try:
            cursor = connection.execute(query)
            names = [description[0] for description in cursor.description or ()]
            rows = cursor.fetchall()
        finally:
            connection.close()
        missing = [column for column in columns if column not in names]
        if missing:
            raise RuntimeError(
                f"the query on '{archive}' returns no column for the declared field(s) "
                f"{', '.join(repr(name) for name in missing)}; it returns {names}"
            )

        cache = Path(gettempdir()) / "ekatlas-sqlite"
        cache.mkdir(parents=True, exist_ok=True)
        destination = cache / f"rows-{_cache_key(archive, member)}.tsv"
        with destination.open("w", newline="", encoding="utf-8") as sink:
            writer = csv.writer(sink, delimiter="\t")
            writer.writerow(names)
            writer.writerows(rows)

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
    return layout.format == SQLITE_FORMAT


def _property(table: AssetTable, name: str) -> str:
    layout = table.asset.layout
    if layout is None:
        return ""
    return str(layout.properties.get(name, ""))


def _location(table: AssetTable) -> str:
    layout = table.asset.layout
    if layout is None:
        raise ValueError("a sqlite table requires a layout")
    member = layout.members.get(table.relation_name)
    if member is None:
        return str(layout.locator)
    return f"{str(layout.locator).rstrip('/')}/{member}"


__all__ = [
    "SQLITE_FORMAT",
    "SQLITE_KIND",
    "SqliteQueryExecutor",
    "SqliteQueryPlanner",
    "database_path",
]
