HANDOFF STATE (after B-100)

Repo /home/paul/Repos/ekatlas-omnipath — git, tree clean.
Build: cd graph && uv run ekatlas run --project project (~4 min; clear /tmp/ekatlas-decode-*, /tmp/ekatlas-fasta-* when /tmp fills).
Gates: uv run --directory graph pyright (0); pytest -q (10 passed, ~3 min); ekatlas check --project project.
Framework: ~/Repos/ekatlas at 34e2779b.

DECLARATION TRAPS THAT EACH COST A BUILD CYCLE (all met repeatedly; check these FIRST):
  1. an asset member MUST be keyed by the RELATION's name, else the decoder falls back to the locator
     (a directory) and fails with "No files found that match the pattern"  [met 3 times]
  2. a definition identity names OUTPUTS: "declares key X twice" or "identity names unknown output Y"
     mean a source relation and a derived relation share a name, or the tuple names a field the
     relation does not publish  [met 3 times]
  3. declared field names must equal the reader's normalisation of the file's header, or the file's
     positional order; the error lists what the source actually exposes  [met 3 times]
  4. a declared row predicate must name a DECLARED field, not the file's header  [met 2 times]
  5. scan options: ragged rows and undecodable bytes need strict_mode=false + null_padding=true and/or
     ignore_errors=true; BUT null_padding conflicts with the parallel scanner when the file QUOTES
     NEWLINES (drop null_padding, do not disable the reader)  [the F-21 class, met 5 times]
  6. a Stage's computed outputs are non-nullable: `.alter_rows().drop_null()` on them raises
  7. a stale plan looks like a source defect: delete graph/build/workflow_plan.json + build_report.json
  8. `ekatlas evaluation run --result` refuses a NESTED json object ("Extra data"): flatten it

CURRENT BUILD: 8,895,887 nodes / 6,918,891 edges; 0 duplicate node keys, 0 duplicate edge keys, 0 orphan edges.
ekatlas check: Nodes (7), Edges (15), Source relations (97), Derived relations (265), Bindings (106).
DIFFERENTIAL: symbol as stated 30.5%; symbol complexes expanded 98.7%; accession as stated 23.2%;
accession expanded 62.6%; enzsub 36.8%. Identity links total 925,008.

B-100 (last turn): mir2dis, the disease resource's microRNA-target pairs -> 691 edges.
- asset/mir2dis.py (prose header skipped, symbol-shaped target scope, ignore_errors for an undecodable
  byte, NO null_padding because the file quotes newlines) + mir2dis_rows + mir2dis_actions + an edge
  binding keyed with its own source marker + two side stages.
- All eight build attempts were declaration matters, none a reading matter (see the trap list).
- Ledger: proposal P-98, revision B-100, evaluation.

B-99 (last turn): ncRDeathDB, non-coding RNA actions on cell-death genes -> 3,021 edges.
- asset/ncrdeathdb.py + ncrdeath_rows + ncrdeath_actions (human/mouse/rat scope) + an edge binding
  keyed by RNA, gene, reference, effect AND source + two side stages.
- Ledger: proposal P-97, revision B-99, evaluation.

B-99 (last turn): ncRDeathDB, non-coding RNA actions on cell-death genes.
- asset/ncrdeathdb.py (scan options for a ragged row and an undecodable byte sequence) + ncrdeath_rows
  + ncrdeath_actions (human/mouse/rat scope) + an edge binding keyed by RNA, gene, reference, effect
  AND source + two side stages. 3,021 post-transcriptional edges.
- First source in several revisions that adds edges to a layer a consumer follows.
- Ledger: proposal P-97, revision B-99, evaluation.

B-98: Vesiclepedia, the second vesicle-cargo resource.
- asset/vesiclepedia.py + vesicle_cargo (human scope) + a DERIVED relation vesiclepedia_cargo_claims
  (groups rows by gene and kind, so annotation and edge are keyed once) + bindings + gene side +
  an identity stage. 29,399 human annotations.
- F-45: copying a binding from another source left the template's resource name inside a larger
  literal, so the new edges pointed at the OLD resource's annotation nodes (5,666 duplicate keys).
- TEMPLATE COPYING RULE: after copying a declaration, grep for every occurrence of the template's
  resource name, including inside longer strings, and check the binding purpose names the relation.
- Ledger: finding F-45, proposal P-96, revision B-98, evaluation.

B-98 (last turn): Vesiclepedia, the second vesicle-cargo resource.
- asset/vesiclepedia.py + vesicle_cargo (human scope) + a DERIVED relation vesiclepedia_cargo_claims
  (groups rows by gene and kind, so annotation and edge are keyed once) + bindings + gene side +
  an identity stage. 29,399 human annotations.
- F-45: copying a binding from another source left the template's resource name inside a larger
  literal, so the new edges pointed at the OLD resource's annotation nodes (5,666 duplicate keys).
- Ledger: finding F-45, proposal P-96, revision B-98, evaluation.
- TEMPLATE COPYING RULE (recorded): after copying a declaration, grep for every occurrence of the
  template's resource name, including inside longer strings, and check the binding purpose names the
  relation it now reads.

B-97: ExoCarta vesicle cargo.
- asset/exocarta.py (human scope) + cargo + annotation + HAS_ANNOTATION + gene side + identity stage.
  13,873 human annotations; identity links 919,745 -> 921,010.
- F-44: the resource writes the kind of substance as both 'protein' (5,501) and 'Protein' (6,464):
  one kind appears as two. Carried as stated and recorded, not normalised.
- Ledger: finding F-44, proposal P-95, revision B-97, evaluation.
- REJECTED with reasons: macdb (only 1,275 of 38,565 rows state an EFO id, ~940 terms, junk such as
  '35.9'); metanetx chem_xref (3.4M rows keyed on MNX ids the graph does not hold - islands, not
  links); uniprot_pdb (entry-level PDB keys vs the graph's chain-level ones).

B-97 (last turn): ExoCarta vesicle cargo.
- asset/exocarta.py (human scope declared) + cargo + annotation + HAS_ANNOTATION + gene side +
  an identity stage from the same rows (Entrez and symbol together).
- 13,873 human annotations; identity links 919,745 -> 921,010.
- F-44: the resource writes the kind of substance as both 'protein' (5,501) and 'Protein' (6,464):
  one kind appears as two in the graph. Carried as stated and recorded, not normalised.
- Ledger: finding F-44, proposal P-95, revision B-97, evaluation.
- REJECTED this turn with reasons: macdb (only 1,275 of 38,565 rows state an EFO id, ~940 terms, and
  the EFO column holds junk such as '35.9'); metanetx chem_xref (3.4M rows keyed on MNX ids the graph
  does not hold - a large set of new islands, low marginal value); uniprot_pdb (entry-level PDB keys,
  the graph's structure keys are chain-level).

B-96 (last turn): the Ensembl gene identifier and symbol list -> identity links.
- asset/ensembl.py (two positional fields; the export's trailer line needed scan options and a scope
  over it - F-21 again) + ensembl_genes + the EnsemblGeneToSymbolRows identity stage.
- Identity links 870,614 -> 919,745 (+49,131). ENSEMBL molecules 3,354 -> 49,239; HGNC -> 74,379.
- The B-77 limitation is RESOLVED: the binding-site resource's target genes were keyed in the genome
  system with no map from it; there is now a map, so those keys are reachable from symbols.
- Ledger: proposal P-94, revision B-96, evaluation.
- Identity map total: 669,493 (B-90) -> 919,745 (B-96). Four consecutive identity sources. The
  differential cannot see any of it by construction: it compares pairs within one namespace and an
  identity link does not rewrite an edge key.

B-95 (last turn): the complex expansion in the comparison.
- graph/scripts/omnipath_differential.py expands an export complex on either side and prints both the
  as-stated and the expanded reading for each space. NO graph change.
- The SIGNOR block is answered: all 50,980 absent sides were COMPLEX: identifiers.
- Ledger: finding F-43, proposal P-93, revision B-95, evaluation.
- LESSON for all future comparisons: check whether the other side packs entities (complexes, lists)
  into one identifier BEFORE concluding the graph lacks the claim.

B-94 (last turn): the splice-variant container -> identity links (new FASTA decoder).
- modules/fasta.py: reads a sequence container's HEADER LINES as a table (gzip/bzip2/xz/plain),
  registered in the manifest. The project had no decoder for a sequence container.
- asset/unip_iso.py + variant_headers + relation/derived/molecule_identity/_isoforms.py: the variant
  accession (P48347-2) resolves onto its entry (P48347). 41,374 links.
- Identity links 829,240 -> 870,614. This is the FIRST same-system identity stage, and it is the
  remedy for the isoform-suffix trap recorded as F-22.
- Ledger: proposal P-92, revision B-94, evaluation.
- NOTE: identity-map growth has now come from three consecutive sources (RefMet, BiGG, unip_iso) and
  the differential cannot see any of it; the graph's own measures are the identity-link counts.

B-93 (last turn): psite_reg, the withdrawn file, now reads.
- asset/psite_reg.py (skip 3, strict_mode=false, null_padding=true, quote=none, human scope) +
  regulatory_sites + TWO annotation bindings (the site; the function the file states) + two
  HAS_ANNOTATION bindings + the protein side.
- 12,077 sites and 10,595 functions -> 22,672 annotations. Source relations 90 -> 91.
- The withdrawal from B-88 is resolved: no previously attempted source is left unread.
- Not read (declared): the process, protein-interaction and other-interaction free-text columns.
- Ledger: proposal P-91, revision B-93, evaluation.
- PATTERN now recorded twice: a source that fails the reader is usually a SCAN-OPTION matter
  (strict_mode/null_padding/quote), and the fix is to try those before withdrawing.

B-92 (last turn): the BiGG metabolite table -> identity map.
- asset/bigg.py (ragged tab table: strict_mode=false + null_padding=true needed, F-21 recurs) +
  bigg_metabolites + relation/derived/molecule_identity/_bigg.py: one stage splitting the PACKED
  'database_links' column into a row per link (system + identifier from the address), then five
  stages for CHEBI, HMDB, KEGG, InChIKey and LipidMaps.
- Identity links 812,665 -> 829,240 (+16,575). New namespaces: BIGG 3,315 molecules; the other
  chemical namespaces each grew.
- Differential unchanged: identifiers again; the effect is on the identity map.
- Ledger: proposal P-90, revision B-92, evaluation.
- NOTE: two identity-map sources in a row (RefMet, BiGG) both landed; the identity map is now the
  fastest-growing part of the graph and the differential does not measure it.

B-91 (last turn): the RefMet metabolite reference list -> identity map.
- asset/refmet.py + refmet_metabolites + SEVEN identity stages: the list id to each of its six
  systems, plus HMDB -> CHEBI directly (9,069 links: the FIRST direct bridge between the graph's two
  metabolite systems, which were reachable from each other only through RAMP before).
- Identity links 669,493 -> 812,665 (+143,172). New systems: REFMET 37,558 molecules, PUBCHEM 37,126,
  INCHIKEY 35,586, LIPIDMAPS 13,886, KEGG 6,246; CHEBI molecules 24,089 -> 39,620.
- Differential unchanged (identifiers, not interactions); the evaluation says the effect is on the
  identity map, which the differential does not measure.
- Ledger: proposal P-89, revision B-91, evaluation.
- NOTE for future sources: a reference list that states several systems on one row is the cheapest
  way to grow the identity map; unichem was checked and its shipped pair (src1 to src22) is not
  useful here, pmidb is E. coli and out of scope.

B-90 (last turn): the proteomemap protein abundance matrix.
- asset/proteomemap.py + proteomemap_expression (30 tissue columns) + proteomemap_abundances
  (a stage per column, unioned: one claim per protein and tissue) + annotation + HAS_EXPRESSION
  bindings + proteomemap_molecules. 30,057 proteins x 30 tissues -> 901,680 annotations.
- F-42: the framework states a declared column name separating letter and digit runs (CD4 Cells ->
  cd_4_cells) while the decoder dropped separators (cd4_cells), so two columns were unaddressable by
  any declaration. The decoder now resolves a declared name under both rules.
- Ledger: proposal P-88, revision B-90, evaluation, finding F-42.
- NEXT: the same wide-matrix pattern recurs (bigg, refmet, swisslipids are matrices of chemistry);
  otherwise the remaining candidate list is the SIGNOR identifier handling (F-41 says no file closes
  it) and the sources whose files need a decoder the project does not have.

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

CANDIDATE WITH A PLAN (not started): netpath_psimi, the NetPath PSI-MI export.
- sources/netpath_psimi/url__NetPath_PSI-MI.zip holds 26 XML files (one per pathway), each an
  entrySet of ~40 entries; each entry has interactorList (interactor id + names/shortLabel TEXT +
  xref/primaryRef@db,@id), interactionList (interaction with two participant elements, each holding
  an interactorRef, plus an interactionType and a pubmed xref).
- It would add INTERACTS_WITH edges, i.e. a layer the differential measures. Three decoder gaps:
  (1) xml_attributes reads ATTRIBUTES only, so a child's TEXT (shortLabel) is unreadable;
  (2) children are one level deep, so xref/primaryRef@id needs a path;
  (3) with 26 files read as a glob, ids are per file, so the join participant->interactor needs a
  per-file key (headered-text has `filename`; xml_attributes does not).
- Reading it is a decoder extension plus two relations and a join, not a template copy.
- Checked and NOT a candidate: sources/psimi is already read (asset psi_mi publishes the MI terms;
  1,658 OBO:MI nodes with names are in the build).
HANDOFF STATE (after B-99)

Repo /home/paul/Repos/ekatlas-omnipath — git, tree clean.
Build: cd graph && uv run ekatlas run --project project (~4 min; clear /tmp/ekatlas-decode-*, /tmp/ekatlas-fasta-* when /tmp fills).
Gates: uv run --directory graph pyright (0); pytest -q (10 passed, ~3 min); ekatlas check --project project.
Framework: ~/Repos/ekatlas at 34e2779b. Harness gotchas that each cost a cycle:
  * a stale plan looks like a source defect: delete graph/build/workflow_plan.json and build_report.json;
  * `ekatlas evaluation run --result` rejects a NESTED json object ("Extra data"): flatten it;
  * an asset member must be keyed by the RELATION's name, else the decoder falls back to the locator
    (a directory) and the build fails with "No files found that match the pattern";
  * two declarations may not share a key name (a source relation and a derived relation must differ);
  * a Stage's computed outputs are non-nullable: `.alter_rows().drop_null()` on them raises.

CURRENT BUILD: 8,895,626 nodes / 6,918,200 edges; 0 duplicate node keys, 0 duplicate edge keys, 0 orphan edges.
ekatlas check: Nodes (7), Edges (15), Source relations (96), Derived relations (262), Bindings (105).
DIFFERENTIAL: symbol as stated 30.5%; symbol complexes expanded 98.7%; accession as stated 23.2%;
accession expanded 62.6%; enzsub 36.8%. Identity links total 925,008.

B-99 (last turn): ncRDeathDB, non-coding RNA actions on cell-death genes.
- asset/ncrdeathdb.py (scan options for a ragged row and an undecodable byte sequence) + ncrdeath_rows
  + ncrdeath_actions (human/mouse/rat scope) + an edge binding keyed by RNA, gene, reference, effect
  AND source + two side stages. 3,021 post-transcriptional edges.
- First source in several revisions that adds edges to a layer a consumer follows.
- Ledger: proposal P-97, revision B-99, evaluation.

B-98: Vesiclepedia, the second vesicle-cargo resource.
- asset/vesiclepedia.py + vesicle_cargo (human scope) + a DERIVED relation vesiclepedia_cargo_claims
  (groups rows by gene and kind, so annotation and edge are keyed once) + bindings + gene side +
  an identity stage. 29,399 human annotations.
- F-45: copying a binding from another source left the template's resource name inside a larger
  literal, so the new edges pointed at the OLD resource's annotation nodes (5,666 duplicate keys).
- TEMPLATE COPYING RULE: after copying a declaration, grep for every occurrence of the template's
  resource name, including inside longer strings, and check the binding purpose names the relation.
- Ledger: finding F-45, proposal P-96, revision B-98, evaluation.

B-98 (last turn): Vesiclepedia, the second vesicle-cargo resource.
- asset/vesiclepedia.py + vesicle_cargo (human scope) + a DERIVED relation vesiclepedia_cargo_claims
  (groups rows by gene and kind, so annotation and edge are keyed once) + bindings + gene side +
  an identity stage. 29,399 human annotations.
- F-45: copying a binding from another source left the template's resource name inside a larger
  literal, so the new edges pointed at the OLD resource's annotation nodes (5,666 duplicate keys).
- Ledger: finding F-45, proposal P-96, revision B-98, evaluation.
- TEMPLATE COPYING RULE (recorded): after copying a declaration, grep for every occurrence of the
  template's resource name, including inside longer strings, and check the binding purpose names the
  relation it now reads.

B-97: ExoCarta vesicle cargo.
- asset/exocarta.py (human scope) + cargo + annotation + HAS_ANNOTATION + gene side + identity stage.
  13,873 human annotations; identity links 919,745 -> 921,010.
- F-44: the resource writes the kind of substance as both 'protein' (5,501) and 'Protein' (6,464):
  one kind appears as two. Carried as stated and recorded, not normalised.
- Ledger: finding F-44, proposal P-95, revision B-97, evaluation.
- REJECTED with reasons: macdb (only 1,275 of 38,565 rows state an EFO id, ~940 terms, junk such as
  '35.9'); metanetx chem_xref (3.4M rows keyed on MNX ids the graph does not hold - islands, not
  links); uniprot_pdb (entry-level PDB keys vs the graph's chain-level ones).

B-97 (last turn): ExoCarta vesicle cargo.
- asset/exocarta.py (human scope declared) + cargo + annotation + HAS_ANNOTATION + gene side +
  an identity stage from the same rows (Entrez and symbol together).
- 13,873 human annotations; identity links 919,745 -> 921,010.
- F-44: the resource writes the kind of substance as both 'protein' (5,501) and 'Protein' (6,464):
  one kind appears as two in the graph. Carried as stated and recorded, not normalised.
- Ledger: finding F-44, proposal P-95, revision B-97, evaluation.
- REJECTED this turn with reasons: macdb (only 1,275 of 38,565 rows state an EFO id, ~940 terms, and
  the EFO column holds junk such as '35.9'); metanetx chem_xref (3.4M rows keyed on MNX ids the graph
  does not hold - a large set of new islands, low marginal value); uniprot_pdb (entry-level PDB keys,
  the graph's structure keys are chain-level).

B-96 (last turn): the Ensembl gene identifier and symbol list -> identity links.
- asset/ensembl.py (two positional fields; the export's trailer line needed scan options and a scope
  over it - F-21 again) + ensembl_genes + the EnsemblGeneToSymbolRows identity stage.
- Identity links 870,614 -> 919,745 (+49,131). ENSEMBL molecules 3,354 -> 49,239; HGNC -> 74,379.
- The B-77 limitation is RESOLVED: the binding-site resource's target genes were keyed in the genome
  system with no map from it; there is now a map, so those keys are reachable from symbols.
- Ledger: proposal P-94, revision B-96, evaluation.
- Identity map total: 669,493 (B-90) -> 919,745 (B-96). Four consecutive identity sources. The
  differential cannot see any of it by construction: it compares pairs within one namespace and an
  identity link does not rewrite an edge key.

B-95 (last turn): the complex expansion in the comparison.
- graph/scripts/omnipath_differential.py expands an export complex on either side and prints both the
  as-stated and the expanded reading for each space. NO graph change.
- The SIGNOR block is answered: all 50,980 absent sides were COMPLEX: identifiers.
- Ledger: finding F-43, proposal P-93, revision B-95, evaluation.
- LESSON for all future comparisons: check whether the other side packs entities (complexes, lists)
  into one identifier BEFORE concluding the graph lacks the claim.

B-94 (last turn): the splice-variant container -> identity links (new FASTA decoder).
- modules/fasta.py: reads a sequence container's HEADER LINES as a table (gzip/bzip2/xz/plain),
  registered in the manifest. The project had no decoder for a sequence container.
- asset/unip_iso.py + variant_headers + relation/derived/molecule_identity/_isoforms.py: the variant
  accession (P48347-2) resolves onto its entry (P48347). 41,374 links.
- Identity links 829,240 -> 870,614. This is the FIRST same-system identity stage, and it is the
  remedy for the isoform-suffix trap recorded as F-22.
- Ledger: proposal P-92, revision B-94, evaluation.
- NOTE: identity-map growth has now come from three consecutive sources (RefMet, BiGG, unip_iso) and
  the differential cannot see any of it; the graph's own measures are the identity-link counts.

B-93 (last turn): psite_reg, the withdrawn file, now reads.
- asset/psite_reg.py (skip 3, strict_mode=false, null_padding=true, quote=none, human scope) +
  regulatory_sites + TWO annotation bindings (the site; the function the file states) + two
  HAS_ANNOTATION bindings + the protein side.
- 12,077 sites and 10,595 functions -> 22,672 annotations. Source relations 90 -> 91.
- The withdrawal from B-88 is resolved: no previously attempted source is left unread.
- Not read (declared): the process, protein-interaction and other-interaction free-text columns.
- Ledger: proposal P-91, revision B-93, evaluation.
- PATTERN now recorded twice: a source that fails the reader is usually a SCAN-OPTION matter
  (strict_mode/null_padding/quote), and the fix is to try those before withdrawing.

B-92 (last turn): the BiGG metabolite table -> identity map.
- asset/bigg.py (ragged tab table: strict_mode=false + null_padding=true needed, F-21 recurs) +
  bigg_metabolites + relation/derived/molecule_identity/_bigg.py: one stage splitting the PACKED
  'database_links' column into a row per link (system + identifier from the address), then five
  stages for CHEBI, HMDB, KEGG, InChIKey and LipidMaps.
- Identity links 812,665 -> 829,240 (+16,575). New namespaces: BIGG 3,315 molecules; the other
  chemical namespaces each grew.
- Differential unchanged: identifiers again; the effect is on the identity map.
- Ledger: proposal P-90, revision B-92, evaluation.
- NOTE: two identity-map sources in a row (RefMet, BiGG) both landed; the identity map is now the
  fastest-growing part of the graph and the differential does not measure it.

B-91 (last turn): the RefMet metabolite reference list -> identity map.
- asset/refmet.py + refmet_metabolites + SEVEN identity stages: the list id to each of its six
  systems, plus HMDB -> CHEBI directly (9,069 links: the FIRST direct bridge between the graph's two
  metabolite systems, which were reachable from each other only through RAMP before).
- Identity links 669,493 -> 812,665 (+143,172). New systems: REFMET 37,558 molecules, PUBCHEM 37,126,
  INCHIKEY 35,586, LIPIDMAPS 13,886, KEGG 6,246; CHEBI molecules 24,089 -> 39,620.
- Differential unchanged (identifiers, not interactions); the evaluation says the effect is on the
  identity map, which the differential does not measure.
- Ledger: proposal P-89, revision B-91, evaluation.
- NOTE for future sources: a reference list that states several systems on one row is the cheapest
  way to grow the identity map; unichem was checked and its shipped pair (src1 to src22) is not
  useful here, pmidb is E. coli and out of scope.

B-90 (last turn): the proteomemap protein abundance matrix.
- asset/proteomemap.py + proteomemap_expression (30 tissue columns) + proteomemap_abundances
  (a stage per column, unioned: one claim per protein and tissue) + annotation + HAS_EXPRESSION
  bindings + proteomemap_molecules. 30,057 proteins x 30 tissues -> 901,680 annotations.
- F-42: the framework states a declared column name separating letter and digit runs (CD4 Cells ->
  cd_4_cells) while the decoder dropped separators (cd4_cells), so two columns were unaddressable by
  any declaration. The decoder now resolves a declared name under both rules.
- Ledger: proposal P-88, revision B-90, evaluation, finding F-42.
- NEXT: the same wide-matrix pattern recurs (bigg, refmet, swisslipids are matrices of chemistry);
  otherwise the remaining candidate list is the SIGNOR identifier handling (F-41 says no file closes
  it) and the sources whose files need a decoder the project does not have.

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

IN FLIGHT (after B-98): netpath_psimi, the NetPath PSI-MI export.
- sources/netpath_psimi/url__NetPath_PSI-MI.zip holds 26 XML files (one per pathway), each an
  entrySet with ~40 entries; each entry has interactorList (proteins with cross-references),
  participantList (participants referencing interactors) and interactionList.
- Plan: add glob-member support to modules/xml_attributes.py (headered-text already has it, added at
  B-77), read the interactors and the participants as two tables from the same files, join
  participant->interactor in a derived relation, and bind the pairs as INTERACTS_WITH edges so the
  interaction layer (the layer the differential measures) gains a source.
- Checked and NOT a candidate: sources/psimi is already read (asset psi_mi publishes the MI terms;
  1,658 OBO:MI nodes with names are in the build).
