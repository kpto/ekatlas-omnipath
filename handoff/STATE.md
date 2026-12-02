HANDOFF STATE (after B-90, ledger-only: no build change)

Repo /home/paul/Repos/ekatlas-omnipath — git, tree clean.
Build: cd graph && uv run ekatlas run --project project (~3-4 min).
Gates: uv run --directory graph pyright (0); pytest -q (10 passed, ~2.5 min); ekatlas check --project project.
Framework: ~/Repos/ekatlas at 34e2779b; after a framework change: cd graph && uv sync --reinstall-package ekatlas.

CURRENT BUILD (unchanged from B-89): 7,631,306 nodes / 5,692,040 edges; 0 duplicate node keys, 0 duplicate edge keys, 0 orphan edges.
ekatlas check: Nodes (7), Edges (15), Source relations (87), Derived relations (206), Bindings (94).
Differential: interactions symbol 25,637/83,952 (30.5%); enzsub symbol triples 14,993/40,746 (36.8%).

B-90 (last turn): quantified the SIGNOR block instead of adding a source.
- sources/go is ALREADY read (the go_ontology asset reads url__go.obo), so it is not a candidate.
- SIGNOR: export states 65,170 accession pairs, graph shares 14,519; of the 50,943 missing,
  48,445 have ONE SIDE THAT IS NOT A PROTEIN ACCESSION in the graph. The graph already reads the whole
  SIGNOR file (43,972 actions). So the block is a ligand-type / identifier-mapping matter, NOT an
  unread file; no new asset closes it. Finding + evaluation recorded.
- NEXT, with reasons: (a) `proteomemap` needs a wide-matrix unpivot (check whether the framework has an
  unpivot RowSource operation before attempting); (b) `go` is done; (c) to move the differential at all,
  the work is identifier/complex handling in the comparison space — a modelling change, to be taken
  deliberately, not a breadth item.

B-89 (last turn): the ChEBI chemical vocabulary.
- modules/obo.py now decompresses gzip/bzip2/xz before reading term stanzas (it read plain text only,
  so a compressed vocabulary yielded no term at all) — F-41.
- asset/chebi.py + chebi_terms + the term binding. Ontology terms 214,690 -> 433,811 (CHEBI 219,121);
  stated annotation terms 77,527, all resolving.
- Ledger: proposal P-87, revision B-89, evaluation.
- NEXT CANDIDATES (all materially different work, not template copies): `go` (36 MB OBO, now readable
  with the same decoder), `proteomemap` (wide expression matrix, needs an unpivot), and the SIGNOR
  identifier/complex handling in the accession space (~51k pairs, the largest measured block).

B-88 (last turn): six modification-site datasets on the psite_ub template.
- psite_ac 22,883 + psite_me 16,400 + psite_sm 8,435 + psite_gl 459 + psite_ga 2,112 + psite_p 239,788
  = 290,077 new annotations; all PSITE annotations 387,869. Source relations 80 -> 86.
- Each is an ANNOTATION (no enzyme in the file, so no modification edge).
- psite_reg was generated then WITHDRAWN: its file states a different head (PROT_TYPE, GENE_ID) and the
  reader cannot sniff its dialect. No asset or relation remains; recorded in the evaluation.
- Ledger: proposal P-86, revision B-88, evaluation.
- NEXT BREADTH: other same-shape families left are mostly two-file resources; the biggest unread
  decodable blocks now are proteomemap (expression matrix, needs an unpivot), the ontologies
  chebi/go (large OBO files, the obo decoder exists), and the interaction sources needing
  identifier handling (SIGNOR block, ~51k pairs).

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
