HANDOFF STATE (after B-86)

Repo /home/paul/Repos/ekatlas-omnipath — git, tree clean.
Build: cd graph && uv run ekatlas run --project project (~2-3.5 min) -> build/graph.jsonl + workflow_plan.json.
Gates: uv run --directory graph pyright (0); pytest -q (10 passed, ~2.5 min); ekatlas check --project project.
Framework: ~/Repos/ekatlas at 34e2779b; after a framework change run: cd graph && uv sync --reinstall-package ekatlas.
Export: ekatlas export --project project --console --snapshot .../graph/build/workflow_plan.json --force --output .../graph/exports/site.
OmniPath exports are NOT kept: re-fetch with
  curl -sS "https://omnipathdb.org/interactions?datasets=omnipath&genesymbols=1&fields=sources,references,curation_effort&format=tsv" -o /tmp/opencode/op_interactions_sources.tsv
  curl -sS "https://omnipathdb.org/enzsub?genesymbols=1&fields=sources,references&format=tsv" -o /tmp/opencode/op_enzsub_sources.tsv
then: uv run python graph/scripts/omnipath_differential.py graph/build/graph.jsonl <export>

CURRENT BUILD: 7,023,025 nodes / 5,304,171 edges; 0 duplicate node keys, 0 duplicate edge keys, 0 orphan edges.
ekatlas check: Nodes (7), Edges (15), Source relations (79), Derived relations (199), Bindings (79).
Predicates 15; record kinds 7.

B-86 (last turn): the humsavar variant source.
- headered-text decoder gained `auto_detect: "false"` (read the file as one declared text column,
  with the dialect off) and `ignore_errors: "true"`; a file whose dialect the sniffer cannot resolve
  (prose header + space-aligned columns) can now be opened at all. F-40.
- asset/humsavar.py (delimiter ",", skip 44, auto_detect false, where on the line) + humsavar_lines +
  relation/derived/humsavar_variants (six fields by position via regex_capture) + annotation node and
  HAS_ANNOTATION bindings (key names the class) + protein side in annotation_molecules + a
  symbol-to-accession identity stage.
- 85,164 variant lines -> 84,033 distinct claims (1,131 repeats collapse); annotations +84,033;
  identity links 669,364 -> 669,493.
- The first build had 30 duplicate node keys (one variant under two classes); the key now names the
  class — the failure the F-36 assertion was added for.
- Disease names are NOT read (free text spanning a variable number of columns) — declared.
- Differential unchanged (this source states variants, not interactions or modifications).
- Ledger: proposal P-84, revision B-86, evaluation, finding F-40.
