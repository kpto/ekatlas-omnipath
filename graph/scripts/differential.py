"""Compare two published graphs row by row.

    uv run python scripts/differential.py OLD.jsonl NEW.jsonl

The comparison is by record key, so it answers three questions a summary count
cannot: which records the later build no longer states, which it newly states,
and whether a layer's counts moved. A graph that only grows is a graph whose
keys are stable; a removed key is a claim the later build contradicts.
"""

from __future__ import annotations

import collections
import json
import sys


def load(path: str):
    nodes: collections.Counter[str] = collections.Counter()
    edges: collections.Counter[str] = collections.Counter()
    kinds: dict[str, str] = {}
    for line in open(path, encoding="utf-8"):
        record = json.loads(line)
        if record["kind"] == "node":
            nodes[record["type"]] += 1
            kinds[record["build_key"]] = record["type"]
        else:
            edges[record["type"]] += 1
    return nodes, edges, kinds


def main(old_path: str, new_path: str) -> None:
    old_nodes, old_edges, old_keys = load(old_path)
    new_nodes, new_edges, new_keys = load(new_path)

    print("== nodes by type ==")
    for kind in sorted(set(old_nodes) | set(new_nodes)):
        before, after = old_nodes.get(kind, 0), new_nodes.get(kind, 0)
        print(f"  {kind:24s} {before:>12,} -> {after:>12,}  ({after - before:+,})")

    print("== edges by type ==")
    for kind in sorted(set(old_edges) | set(new_edges)):
        before, after = old_edges.get(kind, 0), new_edges.get(kind, 0)
        print(f"  {kind:24s} {before:>12,} -> {after:>12,}  ({after - before:+,})")

    removed = set(old_keys) - set(new_keys)
    added = set(new_keys) - set(old_keys)
    print("== keys ==")
    print(f"  shared {len(set(old_keys) & set(new_keys)):,}  removed {len(removed):,}  added {len(added):,}")
    print("  removed by type", collections.Counter(old_keys[k] for k in removed).most_common(6))
    print("  added by type", collections.Counter(new_keys[k] for k in added).most_common(6))


if __name__ == "__main__":
    main(*sys.argv[1:3])
