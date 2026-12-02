HANDOFF STATE (after B-85)

Repo /home/paul/Repos/ekatlas-omnipath — git, tree clean.
Build: cd graph && uv run ekatlas run --project project (~3 min) -> build/graph.jsonl + workflow_plan.json.
Gates: uv run --directory graph pyright (0); pytest -q (10 passed, ~2.5 min); ekatlas check --project project.
Framework: ~/Repos/ekatlas at 34e2779b; after a framework change run: cd graph && uv sync --reinstall-package ekatlas.
Export: ekatlas export --project project --console --snapshot .../graph/build/workflow_plan.json --force --output .../graph/exports/site.

CURRENT BUILD: 6,938,957 nodes / 5,220,044 edges; 0 duplicate node keys, 0 duplicate edge keys, 0 orphan edges.
ekatlas check: Nodes (7), Edges (15), Source relations (78), Derived relations (196), Bindings (77).
Predicates 15; record kinds 7.

B-85 (last turn): CellChatDB complex expansion.
- relation/derived/cellchat_members/: two stages expand one side each on the resource's underscore
  convention; the other side must pass a symbol test; the edge key carries the interaction name.
- CellChatDB edges 1,384 -> 3,596; LIGAND_RECEPTOR 28,417 -> 30,629.
- NEGATIVE RESULT, recorded: the differential did not move (CellChatDB 38.7% -> 38.7%;
  interactions any-relation 25,620 -> 25,637 of 83,952). 2,061 of CellChatDB's 2,769 distinct
  pairs were already stated by another relation, and the export states its pairs in the accession
  space, so the remaining 1,559 pairs are not reachable by expanding this resource.
- F-39: a hyphen in the symbol pattern admits a metabolite bound to a gene (Glu-SLC17A6,
  GABA-GAD1); the scope now excludes any hyphen and states the loss (87 hyphenated HLA-style
  symbols also excluded).
- Ledger: proposal P-83, revision B-85, evaluation, finding F-39.

B-84: the R reference table + cellchatdb.
- modules/rdata.py: registers every object type R's reference table holds (before reading elements) so REFSXP resolves; reads a named OR positional table from one object; now applies a declared `where` (it silently ignored it before -> F-38).
- asset/cellchatdb.py (position 0, single-symbol scope) + pairs + binding + 2 sides. LIGAND_RECEPTOR 27,033 -> 28,417; CellChatDB 1,384 of 3,233 rows read (the rest are complex tokens).
- Differential per source: CellChatDB 36.5% -> 38.7% (the rest needs complex expansion); CellTalkDB 99.9%, iTALK 99.9%, CellCall 100%, talklr 99.9%.
- Findings F-37 (unnamed table list -> positional) and F-38 (declared predicate ignored).
- Ledger: proposal P-82, revision B-84, evaluation.

B-83: celltalkdb and italk (R single-object files).
- modules/rdata.py: reads a single saved R object (RDS, no workspace magic) and the native-encoding string a file written by R >= 3.5 states after the version numbers.
- asset/celltalkdb.py + asset/italk.py + relations + bindings + 4 side stages. LIGAND_RECEPTOR 21,060 -> 27,033.
- Differential per source: CellTalkDB 525 missing -> 2; iTALK 83 missing -> 2.
- Still failing on the R reader: cellchatdb/cellchat (a reference to an earlier object, REFSXP, whose entry the reader does not track) and neuronchat (a list of data frames). icellnet ships csv/xlsx, not R.
- Ledger: proposal P-81, revision B-83, evaluation.

B-82: Guide to Pharmacology interactions + key fixes.
- asset/gtp.py (skip 1 version line, all_varchar, human+accession scope) + gtp_interactions + gtp_targets binding + two sides in target_molecules.
- TARGETS 97,916 -> 115,851; 9,720 GTOP ligand molecules; 17,935 edges.
- F-36: 1,424 edge records shared a build key with DIFFERENT content (innatedb across detection methods/interaction types; 2 microRNA pairs across opposite effects). Keys now carry what distinguishes them.
- tests/test_project.py: the endpoint assertion was already there; added node-key and edge-key uniqueness assertions.
- Correction: earlier '0 duplicate keys' counted nodes only.
- Ledger: proposal P-80, revision B-82, evaluation, finding F-36.

B-81: IPTMnet modification sites into the annotation layer.
- asset/iptmnet.py (headerless 10 fields, all_varchar, human+residue scope) + iptmnet_sites + annotation node binding + HAS_ANNOTATION binding + annotation_molecules (now a union of two stages).
- 164,926 human rows -> 137,199 annotations; UNIPROT molecules +4,416.
- The source states an enzyme as a PRO term on 15,885 rows; not read (no PRO map).
- F-35: a stage identity built by appending a NULLable column drops the row silently -> 672 orphan edges; fixed with default_to('').
- Ledger: proposal P-79, revision B-81, evaluation, finding F-35.

B-80: MIMP site-level modifications (targeted by the differential).
- asset/mimp.py (all_varchar needed: position holds empty strings) + mimp_sites + mimp_kinase_rows (split kinase list, exclude *_GROUP) + mimp_modifications (residue = 8th char of the 15-residue flank + position) + mimp_modifies binding + sides.
- MODIFIES 45,703 -> 55,959 (MIMP 10,256); enzsub symbol triples shared 9,870 -> 14,993 (24.2% -> 36.8%); symbol pairs 5,445 -> 7,892 (25.8% -> 37.4%).
- Ledger: proposal P-78, revision B-80, evaluation.

B-79: KEA kinase-substrate source + symbol-space differential.
- asset/kea.py + kea_kinase_substrates (4 positional fields, site scope) + kea_modifications + kea_modifies binding + sides in modified_molecules; differential now reads enzsub in symbol space too.
- MODIFIES 24,425 -> 45,703 (KEA 21,278); enzsub symbol triples 9,870/40,746 shared (24.2%), pairs 5,445/21,104 (25.8%).
- The differential exposed F-33 (HPRD writes a dash where it names no protein; 173 HGNC:- pairs) and F-34 (28 mouse-style + 12 numeric-only values in the HGNC space). HPRD scope now excludes the dash too.
- Ledger: proposal P-77, revision B-79, evaluation, findings F-33 and F-34.

B-78: THE RESOURCE-LEVEL DIFFERENTIAL (first recorded).
- graph/scripts/omnipath_differential.py compares an OmniPath export to the build: interactions in symbol and accession space, enzsub as pairs and residue triples (normalises residue spelling on both sides).
- Exports fetched from https://omnipathdb.org/interactions?datasets=omnipath&genesymbols=1&format=tsv and .../enzsub?genesymbols=1&format=tsv into /tmp/opencode (not committed).
- Results: symbol pairs shared 20,613 / export 83,952 (24.6% coverage); accession pairs 8,124 / 84,556 (9.6%); enzsub pairs 6,633 / 21,119 (31.4%); residue triples 11,580 / 40,768 (28.4%). Only-export: 63,339 symbol pairs, 14,486 enzsub pairs.
- The differential exposed F-31: HPRD wraps unrecognised symbols in $ ($ZBTB8$); the graph had published HGNC:$ZBTB8$ keys. HPRD scope now excludes marked rows; nodes 6,787,332 -> 6,787,313. F-32: residue spellings differ across sources and must be normalised.
- Ledger: proposal P-76, revision B-78, evaluation, findings F-31 and F-32.

B-77: PAZAR transcription factor binding sites.
- headered-text member option now accepts a pattern (extract every non-empty zip member, return the glob of the scratch copies); needs all_varchar (F-30).
- asset/pazar.py + pazar_tf_targets (12 positional fields, human bare-symbol scope) + pazar_regulations + pazar_regulates binding + two molecule sides.
- 10,028 rows read -> 5,889 REGULATES edges; +3,354 ENSEMBL molecules (new identifier system, no map from it yet); HGNC +22.
- Ledger: proposal P-75, revision B-77, evaluation, finding F-30.

B-76: Adhesome component list.
- asset/adhesome_components.py + adhesome_components + two identity stages (gene->symbol, symbol->accession) + adhesome_molecules + a functional-category annotation (node + HAS_ANNOTATION).
- 232 rows; +232 annotations; identity links +35 only (the proteins were already bridged).
- Ledger: proposal P-74, revision B-76, evaluation.

B-75: KEGG pathway gene sets.
- modules/gmt.py (line-preserving: set id, description, tab-joined members; expansion in a relation) + KeggPws + kegg_gene_sets + kegg_member_rows/kegg_members + kegg_pathway and kegg_participates_in bindings + kegg_molecules.
- 83 pathways, 1,892 members; pathways 35 -> 118; PARTICIPATES_IN 4,179 -> 6,071.
- Ledger: proposal P-73, revision B-75, evaluation.

B-74: CellCellInteractions roles.
- asset/cellcellinteractions.py (tab-delimited, symbol-shaped scope) + cellcell_proteins + ECM/ligand/receptor stages in intercellular_roles; role_molecules now derives the namespace from the key (F-29).
- 3,476 rows read -> 3,871 role records (ecm 433, ligand 1,593, receptor 1,845); has_role edges 1,960 -> 5,831; HGNC molecules +25.
- Ledger: proposal P-72, revision B-74, evaluation, finding F-29.

B-73: Adhesome binding, activation and inhibition rows.
- asset/adhesome.py (comma-delimited, mechanism scope declared) + adhesome_interactions + adhesome_pairs + adhesome_regulations + two bindings + side stages + a consensus assertion stage.
- 6,325 rows -> 5,709 INTERACTS_WITH edges (axel_ppi 3,905, wangz10_ppi 1,048, adhesome.org 756) and 612 REGULATES edges; +13 HGNC molecules, +80 consensus records; 184 pairs lifted to seven sources, 4 at eight.
- Ledger: proposal P-71, revision B-73, evaluation.

B-72: TransmiR transcription factor to microRNA regulations.
- asset/transmir.py + relation/source/transmir/pairs.py (nine positional fields, human scope) + relation/derived/transmir_regulations + binding/molecule/transmir_regulates__molecule.py; two microRNA side stages in regulation_molecules/_sides.py.
- 2,678 rows -> 2,361 regulations (same pair with two effects is two claims); regulates edges 71,080 -> 73,441; MIRNA molecules 85 -> 487.
- Ledger: proposal P-70, revision B-72, evaluation; finding F-28 (positional fields map to the first N columns).

B-70: RaMP metabolite identifiers.
- Census finding: identifiers are in chem_props.chem_source_id ("hmdb:HMDB0000001", "chebi:10041"), NOT in analytesynonym (that table holds names; its source column names the supplying resource, not the system).
- modules/sqlite_query.py: member now optional (gzipped database container, decompressed to cache).
- asset/ramp.py + relation/source/ramp/identifiers.py + RampIdentifierToChemicalRows identity stage.
- identity edges 427,499 -> 669,364; 241,865 RAMP links; 210,696 RAMP keys; HMDB molecule keys 332 -> 217,776 (merging with metachatdb/mebocost keys); CHEBI keys unchanged (24,089 from MatrixDB).
- Ledger: proposal P-69, revision B-70, evaluation recorded.

DECODERS: gmt (one row per line: id, description, tab-joined members), headered-text (zip/tar members, globs, positional, strict_mode/null_padding/all_varchar/compression/quote/escape/where/qualify), mitab, xlsx (sheet option), obo (where option), rdata, xml_attributes (element/attributes/children/member), sqlite_query (member optional, query, cache /tmp/ekatlas-sqlite keyed by path+size+mtime).

DIFFERENTIAL: graph/scripts/differential.py OLD NEW (compares by record key: per-type counts, removed/added).
- B-60 recorded cross-revision: 4eb0c81 (3,262,062 nodes) vs then-HEAD: shared 3,262,062, removed 0, added 2,783,359; every layer untouched by later revisions reported identical counts.
- The B-34 worktree /tmp/opencode/ekatlas-b34 was DELETED to free /tmp. Regenerate: git worktree add /tmp/opencode/ekatlas-b34 4eb0c81; ln -s <repo>/sources /tmp/opencode/ekatlas-b34/sources; cd graph && uv sync && uv run ekatlas run.
- Resource-level differential vs OmniPath: RECORDED at B-78. Re-run: uv run python graph/scripts/omnipath_differential.py graph/build/graph.jsonl <export.tsv>. Fetch exports with curl from omnipathdb.org (see B-78). Needs user: place export under /tmp/opencode or sources/, then uv run python graph/scripts/differential.py <export> graph/build/graph.jsonl.

BREADTH: 78 of 199 sources; 121 unread. Cheap delimited tables exhausted. Remaining need decoders (R nested lists: cellchat/inweb/italk; nested XML beyond one level; 8 GB pfam_up dump) or are duplicate releases (collectri2, cellphonedb vs cellphonedb_git, connectomedb2020/2025, dorothea/dorothea_git).

RECURRING FAILURE MODES (in ledger):
- F-17: a field attribute ending in a digit is silently dropped; declare positional or use name=; identity lists OUTPUT names.
- F-21: scan options needed (compression/quote/escape/padding; a zero skip breaks the sniffer).
- F-22/F-23: version and isoform suffixes block joins; unioning two resolution routes multiplies pairs.
- F-24: a vocabulary with several preferred names per concept -> declared QUALIFY picks the lowest numeric code.
- F-25: filter pushdown sees the header row -> TRY_CAST.
- F-26: a vocabulary file defines another vocabulary's terms -> declared where scope (obo where option).
- ELM/ChEMBL headers normalise (ELMIdentifier -> elmidentifier; metName -> metname).
- A Stage over a join silently yields nothing: build the relation on the join with .distinct().
- A binding purpose must name the relation it reads (philosophy test).

OPERATIONAL: /tmp is tmpfs 240G and fills; delete /tmp/ekatlas-sqlite (~30 GB cache) and /tmp/ekatlas-decode-* when "disk quota exceeded" appears. ChEMBL DB is 29.7 GB uncompressed; its activities table (24.3M rows) join exceeds the build budget (documented limitation).

LEDGER: 84 revisions, 38 findings, ~71 evaluations, in graph/project/journal/events.

IN FLIGHT (started after B-84): CellChatDB complex expansion.
- Goal: state the ligand-receptor pair against each member of a complex side, because the
  resource writes a complex as its members joined by "_" (ITGA3_ITGB1) and every row has at
  most one complex side (3,233 rows = 1,384 both-symbol + 858 complex ligand + 991 complex receptor).
- approach: asset/cellchatdb.py loses its `where`; a NEW derived relation
  relation/derived/cellchat_pairs/ (written: _expand.py with LigandMemberRows and
  ReceptorMemberRows, each expanding one side by split_text(_, "_").expand() and passing the
  other side through regex_capture("^([A-Za-z0-9.-]+)$") so a non-symbol becomes ""),
  then relation.py unions the two stages, filters both symbols non-empty
  (r.left_symbol.equals("").not_().and_(r.right_symbol.equals("").not_())), and publishes.
- still to do: write relation/derived/cellchat_pairs/relation.py; point
  binding/molecule/ligand_receptor__molecule.py cellchat binding and the two CellChat side
  stages in relation/derived/ligand_receptor_molecules/_sides.py at the NEW derived relation;
  remove cellchatdb's asset `where`; build, pytest, check, differential, record B-85.
- key choice: the binding key must include the interaction name, because an expanded pair can
  coincide with a directly stated pair and duplicate edge keys are now refused by the tests.
