"""Compare this graph's claims against an independent OmniPath export.

    uv run python scripts/omnipath_differential.py graph/build/graph.jsonl EXPORT.tsv

The export is OmniPath's own tabular download, so nothing here is derived from
this graph: the comparison answers what an outside resource states that the
graph does not, and what the graph states that the outside resource does not.

A pair can be stated by several layers of this graph, so the comparison reports
two readings of the graph side: the pairs the consensus carries, and the pairs
any relation carries (the consensus together with every molecule-to-molecule
edge). A pair an edge states but no interaction source asserts is a claim the
consensus does not count.

Two export kinds are recognised by their header:

* an interaction export (``source_genesymbol``) is compared in the gene-symbol
  and the accession space;
* an enzyme-substrate export (``enzyme_genesymbol``) is compared in the
  accession and the gene-symbol space, as directed pairs and as residue triples,
  with the residue spelling normalised on both sides.
"""

from __future__ import annotations

import collections
import csv
import json
import re
import sys

System = str


def _normalise_residue(text: str) -> str:
    """A residue as one letter and an offset, whichever spelling the source uses.

    A source may write ``S307``, ``Ser-63`` or a bare letter; the offset is what
    the two sides can be compared on, so a spelling without one yields nothing.
    """
    match = re.match(r"^\s*([A-Za-z]{1,3})[- ]?(\d+)\s*$", text)
    if not match:
        return ""
    return f"{match.group(1)[0].upper()}{match.group(2)}"


def _residue(record: dict) -> str:
    for source in (record, record.get("properties") or {}):
        value = source.get("residue")
        if value is not None:
            text = str(value)
            if text and text != "N/A":
                return _normalise_residue(text)
    return ""


class Graph:
    """The graph's pair claims, read once from a build."""

    def __init__(self, path: str) -> None:
        self.consensus: dict[System, dict[tuple[str, str], int]] = (
            collections.defaultdict(dict)
        )
        self.edges: dict[System, set[tuple[str, str]]] = collections.defaultdict(set)
        self.modifications: set[tuple[str, str, str]] = set()
        self.symbol_modifications: set[tuple[str, str, str]] = set()
        for line in open(path, encoding="utf-8"):
            record = json.loads(line)
            if record["kind"] == "node":
                if record["type"] == "interaction_consensus":
                    left, _, right = str(record["build_key"]).partition(
                        "::CONSENSUS::"
                    )
                    pair = self._pair(left, right)
                    if pair:
                        self.consensus[pair[0]][pair[1]] = int(
                            record["supporting_sources"]
                        )
                continue
            pair = self._pair(
                str(record["source_build_key"]), str(record["target_build_key"])
            )
            if pair:
                self.edges[pair[0]].add(pair[1])
            if record["type"] == "modifies":
                residue = _residue(record)
                for system, target in (
                    ("UNIPROT", self.modifications),
                    ("HGNC", self.symbol_modifications),
                ):
                    left, _, right = (
                        str(record["source_build_key"]),
                        None,
                        str(record["target_build_key"]),
                    )
                    if left.startswith(f"{system}:") and right.startswith(
                        f"{system}:"
                    ):
                        target.add((left[len(system) + 1:], right[len(system) + 1:], residue))

    @staticmethod
    def _pair(left: str, right: str) -> tuple[System, tuple[str, str]] | None:
        if ":" not in left or ":" not in right:
            return None
        system = left.split(":", 1)[0]
        if system != right.split(":", 1)[0]:
            return None
        a = left.split(":", 1)[1]
        b = right.split(":", 1)[1]
        return system, ((a, b) if a <= b else (b, a))

    def consensus_pairs(self, system: str) -> dict[tuple[str, str], int]:
        return self.consensus.get(system, {})

    def any_pairs(self, system: str) -> set[tuple[str, str]]:
        return set(self.consensus.get(system, {})) | self.edges.get(system, set())


def export_rows(path: str) -> list[dict[str, str]]:
    with open(path, encoding="utf-8") as handle:
        return list(csv.DictReader(handle, delimiter="\t"))


def _members(identifier: str, underscores: bool = False) -> list[str]:
    """The proteins an export identifier denotes.

    The export states a complex as ``COMPLEX:`` followed by its members joined by
    underscores, so a pair with a complex on one side is a set of pairs between
    the members. This is the same reading the graph applies to its own resources'
    complexes (see the CellChatDB relation), applied to the export so the two
    sides can be compared at all.
    """
    if identifier.startswith("COMPLEX:"):
        return [part for part in identifier[8:].split("_") if part]
    # In the symbol space the export states a complex as its members joined by
    # underscores, with no marker, so the convention itself is the signal.
    if underscores and "_" in identifier:
        return [part for part in identifier.split("_") if part]
    return [identifier]


def export_pairs(
    rows: list[dict[str, str]],
    first: str,
    second: str,
    expand: bool = False,
    uses_symbols: bool = False,
) -> set[tuple[str, str]]:
    pairs: set[tuple[str, str]] = set()
    for row in rows:
        a = (row.get(first) or "").strip()
        b = (row.get(second) or "").strip()
        if not a or not b:
            continue
        if expand:
            for left in _members(a, underscores=uses_symbols):
                for right in _members(b, underscores=uses_symbols):
                    pairs.add((left, right) if left <= right else (right, left))
        else:
            pairs.add((a, b) if a <= b else (b, a))
    return pairs


def report_sets(name: str, graph: set, export: set, limit: int = 3) -> None:
    shared = graph & export
    print(f"== {name} ==")
    print(f"  graph       {len(graph):>10,}")
    print(f"  export      {len(export):>10,}")
    print(f"  shared      {len(shared):>10,}")
    print(f"  only graph  {len(graph - export):>10,}")
    print(f"  only export {len(export - graph):>10,}")
    if export:
        print(f"  graph covers export {len(shared) / len(export):.1%}")
    print("  sample only in graph ", sorted(graph - export)[:limit])
    print("  sample only in export", sorted(export - graph)[:limit])


def main(build_path: str, export_path: str) -> None:
    rows = export_rows(export_path)
    columns = set(rows[0]) if rows else set()
    print(f"export {export_path}  columns {sorted(columns)}")
    print(f"export rows {len(rows):>10,}")
    graph = Graph(build_path)

    if "source_genesymbol" in columns:
        symbol = export_pairs(rows, "source_genesymbol", "target_genesymbol")
        accession = export_pairs(rows, "source", "target")
        symbol_expanded = export_pairs(
            rows,
            "source_genesymbol",
            "target_genesymbol",
            expand=True,
            uses_symbols=True,
        )
        accession_expanded = export_pairs(rows, "source", "target", expand=True)
        report_sets(
            "interactions, symbol pairs the consensus carries",
            set(graph.consensus_pairs("HGNC")),
            symbol,
        )
        report_sets(
            "interactions, symbol pairs any relation carries",
            graph.any_pairs("HGNC"),
            symbol,
        )
        report_sets(
            "interactions, accession pairs any relation carries",
            graph.any_pairs("UNIPROT"),
            accession,
        )
        # The export states a complex as one identifier; a comparison that does
        # not expand it reads every such pair as absent.
        report_sets(
            "interactions, accession pairs with the export's complexes expanded",
            graph.any_pairs("UNIPROT"),
            accession_expanded,
        )
        report_sets(
            "interactions, symbol pairs with the export's complexes expanded",
            graph.any_pairs("HGNC"),
            symbol_expanded,
        )
        consensus = graph.consensus_pairs("HGNC")
        support = collections.Counter(
            consensus[p] for p in set(consensus) & symbol
        )
        print("  shared symbol pairs by graph support", sorted(support.items())[:8])
    elif "enzyme_genesymbol" in columns:
        accession_pairs: set[tuple[str, str]] = set()
        accession_triples: set[tuple[str, str, str]] = set()
        symbol_pairs: set[tuple[str, str]] = set()
        symbol_triples: set[tuple[str, str, str]] = set()
        for row in rows:
            enzyme = (row.get("enzyme") or "").strip()
            substrate = (row.get("substrate") or "").strip()
            enzyme_symbol = (row.get("enzyme_genesymbol") or "").strip()
            substrate_symbol = (row.get("substrate_genesymbol") or "").strip()
            residue = _normalise_residue(
                f"{(row.get('residue_type') or '').strip()}"
                f"{(row.get('residue_offset') or '').strip()}"
            )
            if enzyme and substrate:
                accession_pairs.add((enzyme, substrate))
                if residue:
                    accession_triples.add((enzyme, substrate, residue))
            if enzyme_symbol and substrate_symbol:
                symbol_pairs.add((enzyme_symbol, substrate_symbol))
                if residue:
                    symbol_triples.add((enzyme_symbol, substrate_symbol, residue))
        report_sets(
            "enzyme-substrate, accession pairs",
            {(e, s) for e, s, _ in graph.modifications},
            accession_pairs,
        )
        report_sets(
            "enzyme-substrate-residue, accession triples",
            {t for t in graph.modifications if t[2]},
            accession_triples,
        )
        report_sets(
            "enzyme-substrate, symbol pairs",
            {(e, s) for e, s, _ in graph.symbol_modifications},
            symbol_pairs,
        )
        report_sets(
            "enzyme-substrate-residue, symbol triples",
            {t for t in graph.symbol_modifications if t[2]},
            symbol_triples,
        )
    else:
        raise SystemExit(f"unrecognised export header: {sorted(columns)}")


if __name__ == "__main__":
    main(*sys.argv[1:3])
