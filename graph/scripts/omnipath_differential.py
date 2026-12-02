"""Compare this graph's claims against an independent OmniPath export.

    uv run python scripts/omnipath_differential.py graph/build/graph.jsonl EXPORT.tsv

The export is OmniPath's own tabular download, so nothing here is derived from
this graph: the comparison answers what an outside resource states that the
graph does not, and what the graph states that the outside resource does not.

Two export kinds are recognised by their header:

* an interaction export (``source_genesymbol``) is compared against the graph's
  pair consensus, in both the gene-symbol and the accession space;
* an enzyme-substrate export (``enzyme_genesymbol``) is compared against the
  graph's modification edges, as directed enzyme-substrate pairs and, where both
  sides state one, as enzyme, substrate and residuePosition triples.

Both sides are reduced to the same shape: an unordered or directed pair, keyed
by the identifier system each states.
"""

from __future__ import annotations

import collections
import csv
import json
import sys


def _normalise_residue(text: str) -> str:
    """A residue as one letter and an offset, whichever spelling the source uses.

    A source may write ``S307``, ``Ser-63`` or a bare letter; the offset is what
    the two sides can be compared on, so a spelling without one yields nothing.
    """
    import re

    match = re.match(r"^\s*([A-Za-z]{1,3})[- ]?(\d+)\s*$", text)
    if not match:
        return ""
    letter = match.group(1)[0].upper()
    return f"{letter}{match.group(2)}"


def _residue(record: dict) -> str:
    """The residue a modification edge states, from the record's own fields."""
    for source in (record, record.get("properties") or {}):
        value = source.get("residue")
        if value is not None:
            text = str(value)
            if text and text != "N/A":
                return _normalise_residue(text)
    return ""


def graph_pairs(path: str, system: str) -> dict[tuple[str, str], int]:
    """Unordered pairs of one identifier system, from the consensus."""
    prefix = f"{system}:"
    pairs: dict[tuple[str, str], int] = {}
    for line in open(path, encoding="utf-8"):
        record = json.loads(line)
        if record["kind"] != "node" or record["type"] != "interaction_consensus":
            continue
        left, _, right = str(record["build_key"]).partition("::CONSENSUS::")
        if not left.startswith(prefix) or not right.startswith(prefix):
            continue
        a, b = left[len(prefix):], right[len(prefix):]
        pairs[(a, b) if a <= b else (b, a)] = int(record["supporting_sources"])
    return pairs


def graph_modifications(path: str) -> set[tuple[str, str, str]]:
    """Directed enzyme, substrate and residue triples, in the accession space."""
    triples: set[tuple[str, str, str]] = set()
    for line in open(path, encoding="utf-8"):
        record = json.loads(line)
        if record["kind"] != "edge" or record["type"] != "modifies":
            continue
        left = str(record["source_build_key"])
        right = str(record["target_build_key"])
        if left.startswith("UNIPROT:") and right.startswith("UNIPROT:"):
            triples.add((left[8:], right[8:], _residue(record)))
    return triples


def export_rows(path: str) -> list[dict[str, str]]:
    with open(path, encoding="utf-8") as handle:
        return list(csv.DictReader(handle, delimiter="\t"))


def export_pairs(
    rows: list[dict[str, str]], first: str, second: str
) -> set[tuple[str, str]]:
    pairs: set[tuple[str, str]] = set()
    for row in rows:
        a = (row.get(first) or "").strip()
        b = (row.get(second) or "").strip()
        if a and b:
            pairs.add((a, b) if a <= b else (b, a))
    return pairs


def report_sets(name: str, graph: set, export: set, limit: int = 4) -> None:
    shared = graph & export
    print(f"== {name} ==")
    print(f"  graph      {len(graph):>10,}")
    print(f"  export     {len(export):>10,}")
    print(f"  shared     {len(shared):>10,}")
    print(f"  only graph {len(graph - export):>10,}")
    print(f"  only export{len(export - graph):>10,}")
    if export:
        print(f"  graph covers export {len(shared) / len(export):.1%}")
    print("  sample only in graph ", sorted(graph - export)[:limit])
    print("  sample only in export", sorted(export - graph)[:limit])


def main(build_path: str, export_path: str) -> None:
    rows = export_rows(export_path)
    columns = set(rows[0]) if rows else set()
    print(f"export {export_path}  columns {sorted(columns)}")

    if "source_genesymbol" in columns:
        symbol = export_pairs(rows, "source_genesymbol", "target_genesymbol")
        accession = export_pairs(rows, "source", "target")
        graph_symbol = graph_pairs(build_path, "HGNC")
        graph_accession = graph_pairs(build_path, "UNIPROT")
        print(f"export rows {len(rows):>10,}")
        report_sets("interactions, unordered gene-symbol pairs",
                    set(graph_symbol), symbol)
        report_sets("interactions, unordered accession pairs",
                    set(graph_accession), accession)
        shared_symbol = set(graph_symbol) & symbol
        support = collections.Counter(graph_symbol[p] for p in shared_symbol)
        print("  shared symbol pairs by graph support", sorted(support.items())[:8])
    elif "enzyme_genesymbol" in columns:
        graph_triples = graph_modifications(build_path)
        graph_pairs_set = {(e, s) for e, s, _ in graph_triples}
        export_pairs_set = set()
        export_triples = set()
        for row in rows:
            enzyme = (row.get("enzyme") or "").strip()
            substrate = (row.get("substrate") or "").strip()
            residue = _normalise_residue(
                f"{(row.get('residue_type') or '').strip()}"
                f"{(row.get('residue_offset') or '').strip()}"
            )
            if enzyme and substrate:
                export_pairs_set.add((enzyme, substrate))
                if residue:
                    export_triples.add((enzyme, substrate, residue))
        print(f"export rows {len(rows):>10,}")
        report_sets("enzyme-substrate, directed accession pairs",
                    graph_pairs_set, export_pairs_set)
        graph_with_residue = {t for t in graph_triples if t[2]}
        report_sets("enzyme-substrate-residue, directed triples",
                    graph_with_residue, export_triples)
        print("  graph triples with a residue",
              f"{len(graph_with_residue):,} of {len(graph_triples):,}")
    else:
        raise SystemExit(f"unrecognised export header: {sorted(columns)}")


if __name__ == "__main__":
    main(*sys.argv[1:3])
