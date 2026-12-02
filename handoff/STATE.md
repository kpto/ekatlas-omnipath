HANDOFF STATE (after B-87)

Repo /home/paul/Repos/ekatlas-omnipath — git, tree clean.
Build: cd graph && uv run ekatlas run --project project (~2-3.5 min).
Gates: uv run --directory graph pyright (0); pytest -q (10 passed, ~2.5 min); ekatlas check --project project.
Framework: ~/Repos/ekatlas at 34e2779b; after a framework change: cd graph && uv sync --reinstall-package ekatlas.
OmniPath exports are not kept; re-fetch (URLs below) then run:
  uv run python graph/scripts/omnipath_differential.py graph/build/graph.jsonl <export>
  https://omnipathdb.org/interactions?datasets=omnipath&genesymbols=1&fields=sources,references,curation_effort&format=tsv
  https://omnipathdb.org/enzsub?genesymbols=1&fields=sources,references&format=tsv

CURRENT BUILD: 7,121,116 nodes / 5,401,963 edges; 0 duplicate node keys, 0 duplicate edge keys, 0 orphan edges.
ekatlas check: Nodes (7), Edges (15), Source relations (80), Derived relations (200), Bindings (81).
Predicates 15; record kinds 7. Differential: interactions symbol 25,637/83,952 (30.5%); enzsub symbol triples 14,993/40,746 (36.8%).

B-87 (last turn): the ubiquitination-site dataset.
- asset/psite_ub.py (tab-delimited under a version line and header block, skip 3, human scope;
  `organism` is declared because the row predicate names it) + ubiquitination_sites + annotation node
  and HAS_ANNOTATION bindings + protein side in annotation_molecules.
- 125,999 lines, 97,792 human sites -> 97,792 annotations (2,842,660 -> 2,940,452).
- Read as an ANNOTATION, not a modification edge: the file names no enzyme (same decision as IPTMnet).
- CORRECTION: the earlier "9,458 rows" for this file was `wc -l` on the compressed file, which counts
  bytes, not lines. Use `zcat | wc -l` for .gz row counts.
- Differential unchanged (sites without enzymes reach neither axis).
- Ledger: proposal P-85, revision B-87, evaluation.
- REMAINING same-file family, not yet read: psite_ac (acetylation), psite_me (methylation),
  psite_sm (sumoylation), psite_gl, psite_ga, psite_reg, psite_p — each the same shape as psite_ub.
  They are cheap to add with this file as the template.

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
