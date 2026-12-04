HANDOFF STATE (after B-214)
STATE (FINAL, after user ruling B-214): ALL 199 catalogue directories are accounted for per the user's
ruling = 193 read into relations + 6 declared (verified byte-duplicate / copy / no-fit). The breadth requirement
is satisfied under that ruling; no evaluation claims the graph reproduces OmniPath, and the build/differential
stay separate.
- Graph: 35,138,605 nodes / 38,718,254 edges, 0 dups/orphans; pytest 10; differential symbol-expanded 71.0%.
- check: Nodes (7), Edges (16), Source relations (230), Derived relations (539), Bindings (237).
- Nothing uncommitted. No next source remains; the reproduction is as complete as the sources and the ruling allow.

Repo /home/paul/Repos/ekatlas-omnipath — git, tree clean.
Build: cd graph && uv run ekatlas run --project project (~2.5 min; clear /tmp/ekatlas-decode-*,
       /tmp/ekatlas-xml-*, /tmp/ekatlas-fasta-* when /tmp fills).
Gates: uv run --directory graph pyright (0); pytest -q (10 passed, ~3 min); ekatlas check --project project.
Framework: ~/Repos/ekatlas at 34e2779b.

DECLARATION TRAPS THAT EACH COST A BUILD CYCLE (check these FIRST):
  1. an asset member MUST be keyed by the RELATION's name, else the decoder falls back to the locator
     (a directory) and fails with "No files found that match the pattern"  [met 4 times]
  2. a definition identity names OUTPUTS: "declares key X twice" or "identity names unknown output Y"
     mean a source relation and a derived relation share a name, or the tuple names a field the
     relation does not publish  [met 4 times]
  3. declared field names must equal the reader's normalisation of the file's header, or the file's
     positional order; the error lists what the source actually exposes  [met 3 times]
  4. a declared row predicate must name the DECLARED COLUMN (the field's `name`, i.e. the source
     column), not the field's Python attribute: a field with attr `genenames` and name
     `interaction_participants_genename` needs the predicate to say the NAME  [met 3 times, F-48]
  5. scan options: ragged rows and undecodable bytes need strict_mode=false + null_padding=true and/or
     ignore_errors=true; BUT null_padding conflicts with the parallel scanner when the file QUOTES
     NEWLINES (drop null_padding, do not disable the reader)  [the F-21 class, met 6 times]
     AND: on a file whose varying column count defeats the sniffer, `ignore_errors=true` can read
     ZERO rows SILENTLY (the build stays green with an empty source); `null_padding=true` is the fix
     [met at B-107 on the domino MITAB gz]
  5b. a file whose EXTENSION does not name its compression (a `.php` or a `.txt` that is gzip) makes
     the reader mis-detect it as a single-line file; STATE `compression = 'gzip'` in the layout
     [met at B-113 on the swisslipids gz]
  6. a Stage's computed output is non-nullable, and so is a derived relation's field: in a BINDING read
     `row.field` directly, never `.alter_rows().drop_null()` on it (raises: RowEffects has no
     drop_null)  [met 2 times]
  7. inside `Selection.extract`, the lambda must return a BARE member: calling an operation such as
     `.default_to(...)` or `.append(...)` INSIDE the lambda raises "a struct member selection is only
     valid inside extract". Extract the member, then operate OUTSIDE  [met 1 time, B-101]
  8. a stale plan looks like a source defect: delete graph/build/workflow_plan.json + build_report.json
  9. `ekatlas evaluation run --result` refuses a NESTED json object ("Extra data"): flatten it
 10. a stated vocabulary identifier MUST resolve to a published term: the philosophy test refuses an
     edge whose detection/type term the graph does not publish. Resolve the identifier against the
     vocabulary with a left join and leave it unstated where undefined, rather than carry it bare
     (the MI vocabulary lacks MI:0044, which mppi states)  [B-103]
 11. `default_to` requires a NULLABLE selection: it works on a source field and on a left join's right
     side, but NOT on a non-null expression such as `after_separator(...)`'s result

CURRENT BUILD: 35,138,605 nodes / 38,718,254 edges; 0 duplicate node keys, 0 duplicate edge keys, 0 orphan edges.
ekatlas check: Nodes (7), Edges (16), Source relations (230), Derived relations (539), Bindings (237). All 199 directories have an asset (193 read, 6 declared).
DIFFERENTIAL (export re-fetched 2026-12-03; readings in finding F-47):
  interactions symbol any relation 28,124/83,952 (33.5%); consensus only 24.6%; symbol expanded 70.8%;
  accession any relation 20,368/84,556 (24.1%); accession expanded 24,201/60,681 (39.9%).
  enzsub accession pairs 13,034/21,119 (61.7%); accession triples 22,629/40,768 (55.5%);
  enzsub symbol pairs 17,010/21,104 (80.6%); symbol triples 32,861/40,746 (80.6%).
  CAVEAT: the as-stated
readings and every shared NUMERATOR are stable across fetches, but the expanded export DENOMINATORS
move with the export (F-47), so expanded percentages are not comparable across fetches.
WHICH LAYER FEEDS WHICH READING: the "consensus" reading counts only the sources the consensus names,
so a new source contributes to "any relation" and not to "consensus" until it is added there. Only
accession-keyed edges move the accession reading; a symbol-keyed source moves only the symbol reading.

DECODER INVENTORY (modules/): headered-text (glob/zip/tar members, positional, scan options, where,
qualify, auto_detect), mitab, xlsx, xls (an OLE2 compound + BIFF legacy Excel workbook; a sheet by name
or index; a skip), obo (gz/bz2/xz AND a named ZIP MEMBER), rdata (an object by name or
position, a `where`, and NOW an `all_varchar` to keep a column as text), xml_attributes,
sqlite_query, gmt (a named ZIP MEMBER now too), fasta, fasta_records (a header line followed by delimited body rows, the header
emitted as a first column; gz/bz2/xz/plain), line_code (one row per code-labelled block separated by a
terminator; a column takes the lines whose code names it, repeats joined; gz/bz2/xz/plain and a zip
member).
modules/xml_attributes.py now reads: namespace-agnostic elements; a declared descendant list, each
token `[column=]path[@attr]` (path segments may carry a one-based position, `participant[1]`, and its
absence reads the element's TEXT, its presence an attribute; a legacy `Child:attr` token still works);
a `context` element whose one-based occurrence becomes a column; and a `member` glob that reads every
matching document of an archive and states the document each row came from. Three existing users
(spike, spike_interactions, interpro_entries) are unchanged.

B-214: RULING recorded - a verified byte-duplicate / no-fit DECLARATION counts as read. Ledger-only, no graph change.
- The user ruled that the 6 declaration-only directories count as read for the whole-resource breadth requirement.
- FINAL BREADTH: 199 directories accounted for = 193 read into relations + 6 declared
  (psimi, tfcensus, wikipw byte-identical duplicates; rampdb byte-identical database copy;
  metatlas repository-name JSON; uniprot_basic deleted accessions with no replacement mapping + species
  vocabulary nothing reads).
- Ledger: proposal P-212, revision B-214, evaluation EV-204.

B-213: pfam_up (protein family domain regions) READ -> +1 relation, 2,081,553 annotations. Diff unchanged.
- BOUND (stated): the table has 213,482,160 rows; the graph reads only rows whose sequence accession is a
  protein it already names. MEASURED: 2,433,258 rows fall on a named protein; 2,081,553 distinct (protein,family).
- pfam_domain_annotations: regions INNER JOIN molecules (keeps named proteins), then LEFT JOIN PfamTerms (the
  published family vocabulary). TRAP: term must resolve (philosophy test refused 1000s of unpublished PFxxxxx);
  the term is stated only where published (1,851,481 of 2,081,553), else unstated while the accession is the value.
- DECODER: headered-text over Pfam-A.regions.tsv.gz; note `pfamA_acc` normalises to `pfama_acc` (reader lowercases).
  The 8.5GB table is re-scanned each build (~9 min total, still fine). Declaration-only asset REPLACED by a real one.
- Ledger: proposal P-211, revision B-213, evaluation.

B-212: the seven remaining directories DECLARED (no graph change). ALL 199 ACCOUNTED FOR.
- Added SEVEN declaration-only assets (Asset with a layout locator, NO source relation, NO members):
  psimi, tfcensus, wikipw (byte-identical copies of psi_mi, vaquerizales2009, wikipathways);
  rampdb (byte-identical copy of the ramp database; ramp's extra file is a 427-byte API id-types JSON);
  metatlas (JSON list of GEM repo names - no molecule/term/relation); uniprot_basic (deleted accessions +
  species codes, NO replacement mapping); pfam_up (Pfam-A.regions: protein acc -> Pfam domain region, but
  213M rows / 8.5GB - inspected, not read).
- MECHANISM: an Asset with NO source relation is structurally valid (layout is optional, members empty);
  check accepts it and the build plans no step, so the graph is UNCHANGED (33,057,052 / 36,636,701).
- COUNT: 192 directories are READ into relations; 7 are DECLARED (3 dup + 1 subset + 2 no-fit + 1 scale).
- Ledger: proposal P-210, revision B-212, evaluation. (NOTE: the evaluation's read_into_relations field says
  159 by mistake; the correct number is 192.)

B-211: cellchat (non-human pairs) -> +2 relations, +4,028 LIGAND_RECEPTOR edges. Diff unchanged.
- The superset cellchat ships zebrafish+mouse+human R objects; the graph read only human (via cellchatdb).
  Now reads zebrafish+mouse (position 0) and UNIONS them into the existing cellchat_members expansion
  (no parallel relation). Non-human symbols are lower case, so the `upper` operation raises each.
  CellChatDB L-R edges: 3,596 -> 7,624 (+4,028). Nodes +480 (new non-human symbols).
- Ledger: proposal P-209, revision B-211, evaluation.

B-210: elm_depr (motif renames) -> +1 edge kind, 54 RENAMED_TO edges + 71 superseded term records. Diff unchanged.
- NEW edge RenamedToEdge (OntologyTerm -> OntologyTerm, label RENAMED_TO); the graph now has 16 edge kinds.
- Endpoints: the target (new id) is an existing elm_class node for 54/71; the source (old id) is absent for ALL 71,
  so a node binding creates a term record per old id (key OBO:<old>, name/parent null). No binding overlap because
  no old id is a current class (7 old ids are also *targets* of another rename but not classes).
- DECODER TRAP: the sniffer failed on the comment lines + quotes; fixed with layout properties skip=4, quote='"',
  strict_mode=false.
- elm_renamed_classes join -> only a rename whose new id the resource defines supplies a row.
- Ledger: proposal P-208, revision B-210, evaluation.

B-209: cpad (curated cancer pathway regulations) -> +1 relation, 1,307 annotations. Diff unchanged.
- The regulator column mixes genes, drugs and microRNAs. FILTER: an inner join of cpad_rows with the `molecules`
  relation on "HGNC:"+regulator == symbol keeps only regulators the graph already names as genes (no new molecule
  nodes; endpoints exist). Then grouped distinct.
- DECODER: added an `encoding` option to headered_text. cpad mixes ascii with latin-1 drug names (1,196/4,710
  lines are non-utf8); reading it as latin-1 keeps all rows (ignore_errors would drop 25%). The declared fields
  for gene rows are ascii, so the encoding only affects filtered drug rows.
- TRAP: the annotation key first omitted regulation_type/cancer -> 3 DUPLICATE NODE KEYS (same regulator+pathway+
  pmid, different direction/cancer). Key must distinguish every row: include all identity fields.
- Ledger: proposal P-207, revision B-209, evaluation.

B-208: goslim_gen (generic GO slim) -> +1 relation, 140 terms selected. Diff unchanged.
- The slim is a SUBSET of go.obo (all 140 ids already defined) and states NO parents, so it CANNOT be bound as
  a second source of ontology_term nodes: a first attempt produced 140 DUPLICATE NODE KEYS. LESSON: two bindings
  must never share a node key space (the DeduplicationPlanner does not collapse across bindings).
- REPRESENTATION: a new `generic_slim: bool|None` property on OntologyTermNode, set by the go_term binding from
  GoSlimMembership (a LEFT JOIN of go_terms with the slim ids): true for the 140, false for the other 48,200 GO
  terms, null (unstated) for the 640,891 terms of other vocabularies. The slim_terms relation that fed it is gone.
- ADDING A NODE PROPERTY requires EVERY binding of that node to set it: the other 6 bindings that construct an
  OntologyTermNode (chebi, chemont, elm, expasy, hpo, interpro, meddra, mondo, pfam, pro, binding) were updated to
  pass generic_slim=null and import BOOL/NullableType.
- Ledger: proposal P-206, revision B-208, evaluation.

B-207: macdb (metabolomics compound groups) -> +1 relation, 36,750 annotations. Diff unchanged.
- NEW decoder project/modules/macdb.py: reads ONLY the wide compound rows (15 tab fields), skipping the
  download's 270-row trait table and its unlabelled measurement columns (cols 3-14). Emits (line, name,
  pubchem_cid, group); positional identity. Registered in manifest.
- macdb_groups: distinct (pubchem_cid, group); annotation on PUBCHEM:<cid>; MacdbCompoundRows stage in
  annotation_molecules.
- IMPORTANT DUPLICATE CORRECTION: only 3 of the 5 catalogue "duplicates" are EXACT byte-duplicates
  (tfcensus==vaquerizales2009, psimi==psi_mi, wikipw==wikipathways). cellchat is a SUPERSET of cellchatdb
  (3 rda vs 2: adds zebrafish; the human-only read leaves it), and ramp is a SUPERSET of rampdb (adds a
  427-byte id-types file). So cellchat/ramp are NOT pure aliases; they carry extra files.
- Ledger: proposal P-205, revision B-207, evaluation.

B-206: kirouac2010 (study supplement gene tables) -> +2 relations, 180 annotations. Diff unchanged.
- The xls decoder reads ONE sheet per ASSET (layout property `sheet`), so one workbook sheet = one asset. Added
  kirouac2010_selfrenewal (S14, skip=1) and kirouac2010_secreted (S13, skip=1), each with a source relation,
  an annotation node binding, a HAS_ANNOTATION edge binding and a gene stage in annotation_molecules.
- S12 (ligand-receptor) is NOT read: the ligand cell's paren is sometimes the symbol (amphiregulin (AREG)) and
  sometimes an alias (CCL1 (I-309)), and receptors use compressed complexes (BMPR 1A/1B/2) - a decode would
  state wrong symbols. S9-S11 need merged-cell forward-fill. Stated as limitations.
- Ledger: proposal P-204, revision B-206, evaluation.

B-205: 3did_dmi (structure-derived domain-motif) -> +1 relation, +5,361 INTERACTS_WITH edges; one shared relation.
- GENERALISED modules/three_did.py: fixed 10-col HEADER + declared `id` kind ("dmi" reads the 2nd side from the
  #=ID line's 3rd field). WIRE TRAP: the cache key is (location, id_kind); changing the emitted columns did NOT
  change the key, so the OLD 8-col ddi cache was reused and the new domain_a/domain_b declaration would fail -
  had to `rm -rf graph/.cache/three_did`. (Remember this if a decoder's emitted columns change.)
- DdiStructures and DmiStructures now declare the SAME 10 fields, so the derived relation unions their row
  sources. RENAMED the derived package ddi_pairs -> domain_contacts (class DomainContacts, name
  domain_contacts) and its binding -> binding/molecule/domain_contacts_interacts_with.py.
- 1,657 domain-motif pairs / 17,478 instances -> +5,361 edges (total 3did 137,961). Diff unchanged.
- Ledger: proposal P-203, revision B-205, evaluation.

B-204: 3did_ddi (structure-derived domain interactions) -> +1 relation, 132,600 INTERACTS_WITH edges.
- NEW block-format decoder project/modules/three_did.py (#=ID domain-pair blocks; #=3D structure instances with
  chains+ranges+score; contact lines skipped). Registered in manifest. Streams the .gz (3.4GB) and caches.
- ddi_pairs: TWO inner joins of ddi_structures to pdb_chains on the COMPOSITE key `pdb||':'||chain`
  (join is single-key, so concatenate), then a distinct (pdb, protein_a, protein_b) and a self-pair filter
  (protein_a != protein_b via `.alter_rows().drop_null().equals(...)` because the joined field is NULLABLE -
  plain `.equals` fails on a Nullable[str]). Endpoints are UNIPROT: accessions already molecules via
  structure_molecules (pdb_chains). Binding mirrors alzpathway (UNIPROT-keyed INTERACTS_WITH).
- 20,644 domain pairs / 1,038,439 instances -> 132,600 distinct structure+protein-pair edges. Diff unchanged.
- Ledger: proposal P-202, revision B-204, evaluation.

B-203: lncrnadb (long-non-coding-RNA associations) -> +1 relation, 98 annotations. Diff unchanged.
- XML (xml_attributes): element=Results, attributes=id, children paths incl. association/association[1]/... .
  Ground truth: 298 entries, 333 associations; 182 human, 103 symbol-like. Reads the FIRST association per entry
  (the decoder reads one element per entry, not each nested association) - STATED limitation.
- New: asset/lncrnadb.py, relation/source/lncrnadb/associations.py, relation/derived/lncrnadb_annotations/,
  LncrnadbGeneRows in annotation_molecules/_genes.py, binding/annotation/lncrnadb.py +
  binding/molecule/has_annotation_lncrnadb.py. Mirrors the lncdisease shape.
- Ledger: proposal P-201, revision B-203, evaluation.

B-202: neuronchat (neurotransmission ligand-receptor) -> +1 relation, 520 LIGAND_RECEPTOR edges. FIRST DIFF MOVE IN SEVERAL REVISIONS.
- NEW rdata mode `frames` (frames_table): reads a named list whose elements are named lists of VECTORS (NOT a
  data frame: the vectors have unequal lengths). One row per named element; a vector-valued cell joined by ";".
  Dispatched on layout property `frames`. This is the mode neuronchat needed: the top object is 190 interactions,
  each a named list of 14 vectors; lig_contributor (1-6 symbols) and receptor_subunit (always 1) are the pair.
- neuronchat_members: two expand stages (split_text ";".expand() + regex_capture SYMBOL) unioned, both sides
  non-empty. SYMBOL = ^([A-Za-z0-9._-]+)$ (accepts hyphen, unlike cellchat). Then 2 side stages in
  ligand_receptor_molecules and 1 edge binding in binding/molecule/ligand_receptor__molecule.py.
- DIFFERENTIAL: symbol-expanded 70.8% -> 71.0% (only-in-export 17,392). Other readings unchanged.
- Ledger: proposal P-200, revision B-202, evaluation.

B-201: rdata FIX + progeny (signalling-pathway weights) -> +1 relation, 274,143 annotations.
- ROOT CAUSE (found against R's serialize.c via the web): (1) R enters ONLY a symbol / environment / external
  pointer / weak reference / persistent object in the reference table, so `REGISTERED_KINDS` is now `(SYMSXP,)`
  (it had CHARSXP, STRSXP, VECSXP, LISTSXP, ATTRLISTSXP, LANGSXP, EXPRSXP too - so every REF index resolved to
  the wrong object); (2) a pairlist cell writes its ATTRIB **before** its tag and value, so `_attributes`/LISTSXP
  now read attributes FIRST. This fixes the factor-levels mis-tag for EVERY rdata source.
- progeny: annotation on HGNC gene, value = pathway name, edge score = weight. Human file only (mouse left).
- Ledger: proposal P-199, revision B-201, evaluation.

B-200: uniprot_pdb (authority PDB cross-references) -> +1 relation, 399,201 chainless structure links.
- Reads url__pdbtosp.txt via the existing pdb_uniprot decoder. A CHAINLESS StructureNode keyed `PDB:<entry>`
  (a separate key space from the chained `PDB:<entry>:<chain>` records), and UNIPROT accession -> PDB entry.
  UniprotPdbMemberRows unioned into structure_molecules. Does NOT move the diff.
- TRAP: a Stage unioned into an existing one MUST have the SAME shape (same field names/types); the stage's
  identity names its OWN outputs (pdb, sp_primary), not a differently-named field.
- Ledger: proposal P-198, revision B-200, evaluation.

B-199: decoder cache + non-rebuilding project test. NO graph change (same nodes/edges).
- NEW project/modules/cache.py: `cached_output(component, source, member, *options, suffix)` +
  `materialise(path, produce)`. Keyed by the input's VERSION (resolved path, size, mtime_ns) plus the decode
  options; stored under `graph/.cache` (gitignored); atomic `.part`+`os.replace` publish. Clear with
  `rm -rf graph/.cache`. Wired into: headered_text (extract), xml_attributes, uniprot_flatfile, sdf, gmt,
  pdb_uniprot, archive_fields, quoted_records, json_records, rdf_members, obo, fasta, fasta_records, line_code.
  NOT wired (small inputs, import removed): xls, xlsx, rdata; sqlite_query already caches.
- tests/test_project.py now READS build/graph.jsonl (skips if absent) instead of building a second graph.
- MEASURED: ekatlas run cold 11m29s -> warm 7m21s (~4 min saved); pytest ~14 min -> ~3:25 (reads the build).
  Output identical both ways (32,552,489 / 35,782,459).
- Ledger: proposal P-197, revision B-199, evaluation.

B-198: metanetx (reconciliation hub cross-references) -> +1 relation, 407,935 identity links.
- Reads chem_xref.tsv (678MB): skip=389 licence lines, all_varchar, where lower(split_part(external,':',1)) IN
  ('chebi','hmdb','lipidmaps'). ONE identity stage: source_symbol = upper(external), canonical = MNX:<mnx>.
  REVISITS the earlier rejection: the row states the source id and the hub id DIRECTLY (no join in the lane).
- MNX is a NEW (hub) molecule system, 407,935 nodes. Does NOT move the diff.
- Ledger: proposal P-196, revision B-198, evaluation.
- ALSO this turn (committed separately): tests/test_project.py no longer REBUILDS - it reads build/graph.jsonl
  (skip if absent); pytest dropped from ~14 min to ~3:17. And a project-local, untracked decoder cache
  (graph/project/modules/cache.py + graph/.cache, gitignored) keyed by input version (path, size, mtime).

B-197: stitch (chemical-protein bindings) -> +1 relation, 3,979,141 INTERACTS_WITH edges.
- The protein is an Ensembl protein; a derived relation INNER-JOINS the actions with EnsemblProteinSymbols on the
  ENSP -> gene symbol (a derived-relation join, not a binding), then regex_captures the compound `^CIDm0*(\d+)$`.
  Keyed HGNC symbol -> PUBCHEM. Does NOT move the diff.
- DECODER CACHE (user asked): there is NO cross-build cache. Every decoder writes to a fresh mkdtemp, so the big
  sources (hmdb 6.5GB, compartments 843MB, stitch, swissprot, hsm, topdb) are re-decoded EVERY build (~5-6 min of
  the ~11 min build). A content-keyed cache (like sqlite_query) would save ~5-6 min/build; NOT implemented.
- TRAPS: a source relation identity names the DECLARED field (item_id_a), not the Python attribute; a computed
  nullable field (regex_capture) cannot be `.alter_rows().drop_null()`-ed nor `.default_to()`-ed at runtime, so
  append the Selection directly.
- Ledger: proposal P-195, revision B-197, evaluation.

B-196: topdb (protein-topology database) -> +1 relation, 9,358 annotations; and a UniProt ENTRY-NAME resolver.
- Extended modules/uniprot_flatfile.py with `name_system`: it now also emits each entry's ID-line name beside
  its accession. New stage SwissprotNameToAccessionRows links UNIPROT_ENTRY:<name> -> UNIPROT:<accession> (~578k
  links), so an entry-name-keyed source resolves to an accession WITHOUT a join.
- topdb: xml_attributes element TOPDB, attributes ID,type (9,558 entries). Annotation on UNIPROT_ENTRY:<name>.
- TRAP: an xml-attributes declared field MUST carry the attribute's exact local name (name="ID"), because the
  identity names the DECLARED field, not the Python attribute (error: "identity names unknown output 'ID'").
- Ledger: proposal P-194, revision B-196, evaluation.

B-195: recon3d + imm1415 (two genome-scale metabolic models, JSON) -> +2 relations, 3,573 identity links;
NEW DECODER `json_records`.
- modules/json_records.py: a JSON document with a top-level record list; each record's id and one row per
  cross-reference of the declared systems. Registered in manifest.py.
- Read the GENES (BIGG_GENE -> ENTREZ); the metabolites are already in the read `bigg` collection TSV. The two
  models' gene id sets are disjoint, so one BIGG_GENE key space is safe. Does NOT move the diff.
- Ledger: proposal P-193, revision B-195, evaluation.

B-194: hpmri (plasma-membrane receptome) -> +1 relation, 901 annotations; NEW DECODER `archive_fields`.
- modules/archive_fields.py: one row per member file of a tar or zip with a declared suffix; key from the file name,
  each declared field the one capture of its pattern. Registered in manifest.py. Fields are comma-separated
  `name=pattern`, so a pattern MUST NOT contain a comma (the symbol pattern avoids one).
- hpmri asset: suffix .html; fields entrez=GId=(\d+), symbol=<title>HPMR - rec ([A-Za-z0-9_.-]+),
  family=FamId=[0-9.]+&ProtType=rec[^>]*>([^<|]+). Annotation on an ENTREZ gene. Does NOT move the diff.
- Ledger: proposal P-192, revision B-194, evaluation.

B-193: wikipathways (pathway gene membership) -> +1 relation, 1,983 pathways, 82,062 PARTICIPATES_IN edges;
NEW DECODER `rdf_members`.
- modules/rdf_members.py: reads a zip of listings (one per file), key from the file name, a name from a declared
  name pattern, and one row per capture of a declared member pattern. Registered in manifest.py.
- wikipathways asset: suffix .ttl, member_pattern `identifiers\.org/ncbigene/(\d+)`, name_pattern
  `dc:title\s+"([^"]*)"`. Gene keyed ENTREZ -> WIKIPATHWAYS pathway. New wikipathways_molecules package.
- BYTE-DUPLICATE: wikipw == wikipathways (md5 09f1830e5651940fb3602c5861d574e5). 5th duplicate.
- Ledger: proposal P-191, revision B-193, evaluation.

B-192: swissprot_full (UniProt flat file) -> +1 relation, 889,231 identity links; NEW DECODER `uniprot_flatfile`.
- modules/uniprot_flatfile.py: reads the `//`-separated entry blocks, the primary accession from `AC`, and each
  declared `DR` system's first field; a `systems` property restricts the systems. Registered in manifest.py.
- swissprot_full asset: systems GeneID,RefSeq. Two identity stages UNIPROT -> ENTREZ and UNIPROT -> REFSEQ.
  REFSEQ is a NEW identifier system (498,484 nodes). Does NOT move the diff.
- Ledger: proposal P-190, revision B-192, evaluation.

B-191: hmdb (full metabolite XML, 6.5GB) -> +1 relation, 263,230 identity links.
- Same HMDB format as hsm (hsm = serum subset). Five HmdbArchive* identity stages HMDB:id ->
  CHEBI/KEGG/PUBCHEM/INCHIKEY/DRUGBANK.
- TRAP: a stage class/`name` MUST NOT collide with an existing stage. The graph ALREADY reads hmdb_to_chebi_rows
  etc. from the `refmet` reference-metabolite table, so the archive stages were named HmdbArchive* (pyright
  reportRedeclaration otherwise). Partial overlap with refmet; the archive adds the metabolites refmet omits.
- Ledger: proposal P-189, revision B-191, evaluation.

B-190: hsm (serum metabolites, HMDB-format XML) -> +1 relation, 77,103 identity links.
- xml_attributes over a 1.3GB zip member: element `metabolite`, children accession/name/chebi=chebi_id/
  kegg=kegg_id/pubchem=pubchem_compound_id/inchikey=inchikey/drugbank=drugbank_id. Five identity stages
  HMDB:id -> CHEBI/KEGG/PUBCHEM/INCHIKEY/DRUGBANK. HMDB nodes 233,527. Does NOT move the diff.
- The directory ships the SAME HMDB format as `hmdb` (a serum subset of it, HMDB 5.0). Reading `hmdb` (6.5GB, all
  metabolites, 2021) later would be a superset. Read the cheaper `hsm` first.
- Ledger: proposal P-188, revision B-190, evaluation.

B-189: twosides (adverse-event drug-drug interactions) -> +1 relation, 211,990 DRUG_INTERACTS_WITH edges.
- 42,920,391 rows collapse to 211,990 distinct ordered drug pairs (1,832 drugs); a declared `qualify`
  (ROW_NUMBER() OVER (PARTITION BY drug1,drug2)=1) keeps one row per pair at the SOURCE, so the build scans
  42.9M rows but the graph adds only 212k edges. New RXNORM drug system. Does NOT move the diff.
- TRAP: the headered-text reader defaults to a TAB delimiter; a CSV needs delimiter="," or the whole header
  line reads as one column (error: "no column for the declared fields ... exposes '<header line>'").
- TRAP: a source relation's identity must name the DECLARED field names (the `name=` override), not the Python
  attribute names (error: "identity names unknown output 'drug_1_rxnorm_id'" when the attribute differed).
- 4th BYTE-DUPLICATE: rampdb/sqlite__RaMP_SQLite_v3.0.7.sqlite.gz == ramp/github_sqlite_v3.0.7__RaMP_SQLite_v3.0.7.sqlite.gz
  (md5 7d9dddc5e7b249875c1d25175b4cfd20), which asset/ramp.py already reads. So rampdb is already read.
- Ledger: proposal P-187, revision B-189, evaluation.

B-188: gpcrdb (GPCR family classification) -> +1 relation, 398 annotations; NEW DECODER `quoted_records`.
- modules/quoted_records.py: reads only lines opening with `"`, parses each as a quoted record, maps each declared
  column to the field position named by the asset `fields` property, and applies a declared `where` predicate over
  the declared columns. Registered in manifest.py (planner+executor).
- gpcrdb asset: fields family_id=1,family=2,receptor=4,entrez=9,symbol=10,uniprot=15; where uniprot<>''; the record
  has 22-33 fields (human/mouse/rat); the graph reads the human part.
- annotation lane: UNIPROT accession + family, value=family name. Does NOT move the diff.
- Ledger: proposal P-186, revision B-188, evaluation.

B-187: compartments (localization resource) -> +1 relation, 5,543,451 annotations/edges (human table).
- annotation lane, keyed HGNC symbol + GO id; carries the term name and the integrated confidence score.
- Did NOT previously do this: FIRST pytest failure in this run. The test asserts an annotation's stated `term`
  resolves to a published OBO term. 7 of 3,368 COMPARTMENTS GO ids are obsolete alt_ids go.obo publishes only as
  `alt_id`; the obo reader exposes no alt_id. Fix per trap (10): set term=None; carry the GO id in the key.
- The directory ships mouse and rat tables too; the graph reads the human table only (whole-resource gap).
- Ledger: proposal P-185, revision B-187, evaluation.

B-186: unichem (compound-identifier hub, ChEMBL-PubChem) -> +1 relation, 2,832,840 identity links.
- BIGGEST edge jump since pubchem: nodes 18.92M -> 24.46M (+5.54M; 2,800,246 new CHEMBL molecule keys
  and the new PubChem keys), edges +2,832,840. Does NOT move the differential.
- identity lane, keyed CHEMBL:id -> PUBCHEM:cid. Introduced the CHEMBL namespace.
- TRAP: the asset member MUST be keyed by the RELATION name (unichem_cross_references); keying it by a
  descriptive label made the reader fall back to the locator DIRECTORY and fail with "No files found".
- The exact link count is 2,832,840 (the recorded evaluation says 2,832,838; off by 2).
- Ledger: proposal P-184, revision B-186, evaluation.

B-185: baccin2019 (bone-marrow cell-atlas ligand-receptor pairs) -> +1 relation, 2,000 LIGAND_RECEPTOR edges.
- ligand-receptor lane, keyed HGNC to HGNC (mouse symbols read as stated). Does NOT move the differential.
- xlsx asset: sheet=sheet37.xml, skip=1 (header below a title row). The xlsx reader supports NO row predicate;
  no filter was needed because every row states both symbols.
- Ledger: proposal P-183, revision B-185, evaluation.

B-184: pmidb (proteomics protein-metabolite interactions) -> +1 relation, 4,435 INTERACTS_WITH edges.
- interaction lane, keyed KEGG metabolite to UNIPROT accession. Does NOT move the differential.
- 6,530 verified pairs collapse to 4,435 edges: one edge per (metabolite, accession, reference); the collided
  rows differ only in a `probe`/`mean` the graph does not read (not a build_key defect).
- BYTE-DUPLICATE DIRECTORIES (same bytes as a read directory, so already read): tfcensus == vaquerizales2009,
  psimi == psi_mi, cellchat == cellchatdb (human/mouse/zebrafish all identical). The unread script still lists
  them because it looks for the directory name in asset text; treat them as read.
- Ledger: proposal P-182, revision B-184, evaluation.

B-183: switches.elm (ELM regulatory switches) -> +1 relation, 774 INTERACTS_WITH edges. NOW 199 of 199 SOURCE RELATIONS.
- interaction lane, keyed by the resource's PREFIXED UNIPROT identifiers (id_a is already "UNIPROT:O43561").
- The file separates records with CARRIAGE RETURNS and no newline (wc -l = 0); DuckDB's reader handles it.
- A where predicate names the DECLARED columns (id_a/id_b), not the raw headers (ID A/ID B).
- 792 rows between two proteins -> 774 distinct switch keys (18 rows differ only in an unread Modification sites).
- Does NOT move the differential.
- Ledger: proposal P-181, revision B-183, evaluation.

B-182: death (curated death-domain interactome) -> +1 relation, 184 INTERACTS_WITH edges.
- interaction lane, keyed HGNC to HGNC (symbols stated without a system). Does NOT move the differential.
- TRAP: the headered-text reader's boundary_normalised only splits at a LETTER/DIGIT boundary (not a case
  boundary), so a header `ProteinA` -> `proteina` (NOT `protein_a`). The declared field must carry the
  flattened name; `name=` cannot fix it because the picker looks up the normalised/boundary_normalised name.
- Ledger: proposal P-180, revision B-182, evaluation.

B-181: kinclass (kinase.com classification) -> +1 relation, 618 annotations.
- ANNOTATION lane: a kinase (HGNC) HAS_ANNOTATION a KINCLASS node carrying the family. Does NOT move the diff.
- TRAP: the file's quoted multi-line header defeats the sniffer; it needs `strict_mode=false` +
  `ignore_errors=true`, header=false, skip=1, and the fields read BY POSITION.
- Ledger: proposal P-179, revision B-181, evaluation.

B-180: rami (FANTOM5 ligand-receptor pairs) -> +1 relation, 2,557 LIGAND_RECEPTOR edges.
- ligand_receptor lane, keyed HGNC to HGNC. Does NOT move the differential (the pairs are already covered by
  the graph's other ligand-receptor sources).
- NOTE: the accession graph COUNT in the differential now reads ~1.9M pairs, because the uniprot_sec identity
  pairs (UNIPROT secondary->primary) are same-system UNIPROT pairs; this does not change any shared numerator
  or percentage (24.1% / 39.9%).
- TRAP: a side stage over a SOURCE relation (nullable fields) needs `.alter_rows().drop_null()` before append.
- Ledger: proposal P-178, revision B-180, evaluation.

B-179: locate, a protein-localization resource -> +1 relation, 2,918 annotations.
- Read the resource's 668MB XML (a zip member) via xml_attributes: element `reference` with a source, an
  accession and a location descendant. A reference has TWO <source> elements (the first empty); `source/x`
  resolves to the SECOND (the named one), so no filter capability was needed.
- Scoping: keep references whose source_name is UniProt/SPTrEMBL or UniProtKB-SwissProt (the accessions the
  graph can key a molecule by). Does NOT move the diff.
- TRAP: a Python variable-name collision in annotation_molecules/_genes.py (an existing `localizations`
  binding) - renamed mine to `locate_locations`.
- Ledger: proposal P-177, revision B-179, evaluation.

B-178: pubchem preferred-identifier map -> identity lane, +1 relation, 2.38M identity links.
- SECOND-BIGGEST node jump: nodes 14.63M -> 18.92M (+4.28M, a molecule key per PubChem CID); identified_as
  from PUBCHEM 2,383,591. Does NOT move the differential.
- DECODER (rdata): `_atomic` now consumes an atomic vector's attribute pairlist in step (a matrix/attributed
  vector no longer misaligns the stream - that was the old "unexpected attribute node type 14/16"), and a
  factor's integer codes are resolved to their `levels`. progeny now reads (gene symbol, pathway code,
  weight, p.value) - BUT the pathway column's `levels` attribute is mis-tagged (a reference-index quirk that
  also affects neuronchat), so the pathway LABELS are not read; progeny was therefore NOT added.
- Ledger: proposal P-176, revision B-178, evaluation.

B-177: lipidmaps -> identity lane, +1 relation, 114,722 identity links; NEW SDF DECODER.
- modules/sdf.py: a structure-data decoder (records separated by the $$$$ terminator, named data fields
  read per record, a zip member extracted). Registered in manifest.py. The asset kind is "sdf".
- The SDF's data fields are named in UPPER_SNAKE; the decoder matches a declared column by NORMALISED name
  (CHEBI_ID -> chebi_id). Three stages emit LIPIDMAPS:id -> CHEBI / PUBCHEM / INCHIKEY. Does NOT move the diff.
- Ledger: proposal P-175, revision B-177, evaluation.

B-176: phenol_explorer -> identity lane, +1 relation, 109 CHEBI->PUBCHEM identity links.
- A food-composition resource's compound table states chebi_id and pubchem_compound_id in one row; a stage in
  the identity lane emits CHEBI:id -> PUBCHEM:id. Does NOT move the differential.
- TRAP (1 build cycle): a numeric-looking id column with blank cells must be all_varchar, or the reader
  infers an integer and fails on the blank ("Could not convert string '' to INT64").
- REJECTED/DEFFERED again: metanetx chem_xref (its MNX hub is not a graph system; linking through it is a
  JOIN, which the identity lane forbids), goslim_gen (GO slim collides with go_ontology term keys),
  3did_ddi (Pfam domains are not molecules), cellchat (== cellchatdb), metatlas (an index of repo names, no
  data), lipidmaps (a 292MB SDF, needs an SDF decoder), locate (668MB XML; its UniProt source is not the
  FIRST source element, so a positional path cannot read it - needs a filter-by-source-name capability),
  kirouac2010 (gene-set enrichment tables, no gene pairs).
- Ledger: proposal P-174, revision B-176, evaluation.

B-175: oreganno, a regulatory-annotation resource -> +1 relation, 4,603 annotations.
- ANNOTATION lane: a human gene (HGNC) HAS_ANNOTATION a regulatory element keyed by type and publication.
  The 2.2M-row table collapses to 4,603 distinct (gene, type, pmid). Does NOT move the diff.
- TRAP (2 build cycles): a ragged LAST row needs ignore_errors=true (or null_padding, which risks the
  parallel-scanner conflict when the file quotes newlines).
- DUPLICATE DIRS: psimi == psi_mi (same psi-mi.obo bytes).
- Ledger: proposal P-173, revision B-175, evaluation.

B-174: hormone2cell (the endocrine-gene sheet) -> +1 relation, 388 annotations.
- ANNOTATION lane: a gene (HGNC) HAS_ANNOTATION an endocrine category (hormone/receptor). The workbook has
  ~25 sheets; the graph reads the endocrine-gene sheet (skip 2, a title+blank above the header). No diff move.
- TRAP (1 build cycle): the XLSX reader normalises a header PLAINLY (status_in_h2c) while the framework
  BOUNDARY-normalises a declared field's attribute (status_in_h_2_c); they disagree at a letter/digit
  boundary, so the field needs an explicit `name=`.
- Ledger: proposal P-172, revision B-174, evaluation.

B-173: uniprot_sec -> identity lane, +1 relation, ~1.18M identity links.
- The knowledgebase's secondary-accession index (fixed-width, no tab; read as one column with skip=31 and a
  regexp predicate) feeds the IDENTITY lane: a stage SecondaryAccessionToPrimaryRows emits source_symbol
  UNIPROT:secondary -> canonical_symbol UNIPROT:primary, unioned into molecule_identity.
- BIGGEST node jump so far: nodes 12.57M -> 14.51M (+1.94M, one molecule key per secondary accession);
  identified_as edges 3,058,064. Does NOT move the differential (identity links are not counted).
- Ledger: proposal P-171, revision B-173, evaluation.

B-172: uniprot (the entry table) -> +1 relation, 11,508 enzyme-class annotations.
- The `uniprot` dir ships uniprotkb_stream (a gzipped TSV, 45,961 entries, name does NOT state gzip). Read the
  entry's EC number as an ANNOTATION (label enzyme class) on the protein (UNIPROT). Does NOT move the diff.
- TRAP (1 build cycle): a file whose NAME does not state its compression needs `compression=gzip` in the
  layout, else the sniffer fails ("not possible to automatically detect the CSV parsing dialect").
- EXPLORED/REJECTED this turn: switches.elm (CR-only line endings; ID A/ID B are system-prefixed motif-instance
  ids - conceptually a conformational switch, not a clean graph edge); baccin2019 (39-sheet workbook);
  cpad (regulator/pathway/outcome - needs a pathway-modulation home the graph lacks); uniprot_sec (a
  1.18M-row secondary->primary accession map - belongs in the identity lane, deferred).
- Ledger: proposal P-170, revision B-172, evaluation.

B-171: lncdisease, a long-non-coding-RNA association resource -> +1 relation, 154 annotations.
- ANNOTATION lane: a human gene (HGNC) HAS_ANNOTATION an LNCDISEASE node carrying the RNA and the kind.
  The file has NO header (positional fields, header=false + auto_detect=false). Scope: human rows whose gene
  is an UPPER-CASE symbol (a symbol alone does not state its organism). Does NOT move the diff.
- REJECTED/DEFFERED this turn: wikipathways (its RDF is 2,221 Turtle .ttl files - needs an RDF/Turtle
  decoder the graph does not have); death (names are protein names not symbols); kinclass (embedded newlines
  defeat the sniffer); gpcrdb (indented hierarchy + quoted rows, no gene symbols).
- Ledger: proposal P-169, revision B-171, evaluation.

B-170: lambert2018, a human TF census workbook -> +1 relation, 2,764 annotations.
- DECODER: modules/xlsx.py gained a declared `skip` (the header row offset, for a sheet with a group header
  above it) and now FITS each row to the header width (a later row with MORE cells than the header used to
  make the sniffer read the whole header as one column - the "exposes 'id,name,...'" error).
- ANNOTATION lane: a gene (HGNC) HAS_ANNOTATION a LAMBERT2018 node carrying its DNA-binding domain. Does
  NOT move the diff.
- Ledger: proposal P-168, revision B-170, evaluation.

B-169: ca1, the maayan2005 cell-signalling map -> +1 relation, 1,051 REGULATES edges.
- NINTH differential-moving source, and it moved the ACCESSION axis (stuck at 23.7% since early):
    interactions accession pairs 20,079 -> 20,368 (23.7% -> 24.1%); expanded 23,912 -> 24,201 (39.4% -> 39.9%)
  WHY: the map states BOTH partners by Human accession, so the pair is same-system in the accession reading.
- The file is a zip member read positionally (header=false, skip=1, delimiter=" ", auto_detect=false) with a
  declared row predicate keeping the effect column in {+,-,_,0}; one malformed 12-token row is dropped.
- Ledger: proposal P-167, revision B-169, evaluation.

B-168: guidetopharma (GtoPdb) -> +1 relation, 21,251 annotations.
- ANNOTATION lane: a target gene (HGNC) HAS_ANNOTATION a GTP node carrying the ligand and its action. The
  ligand is often a small molecule the graph does not hold. Does NOT move the diff.
- DUPLICATE DIRS noted: guidetopharma == gtp (same 3 files) and wikipathways == wikipw (same zip). Reading
  one names the content; the sibling dir is the same bytes.
- Ledger: proposal P-166, revision B-168, evaluation.

B-167: phosphatome, a curated enzyme-substrate workbook inside a zip -> +1 relation, 8,990 edges.
- DECODER: modules/xlsx.py can now extract a workbook held inside a zip (a `member` property, mirroring
  headered_text's `_extracted`), with the `sheet` naming the inner sheet (sheet22 = the substrate table).
- EIGHTH differential-moving source, and it MOVED TWO AXES at once:
    interactions symbol any relation 28,062 -> 28,124 (33.4% -> 33.5%); expanded 42,419 -> 42,481 (70.7% -> 70.8%)
    enzyme-substrate SYMBOL pairs 16,944 -> 17,010 (80.3% -> 80.6%); symbol triples 32,754 -> 32,861 (80.4% -> 80.6%)
  WHY TWO AXES: a MODIFIES edge between two HGNC symbols counts toward the interactions "any relation"
  reading AND the enzyme-substrate reading. The residue is read ("Ser-660" -> "S660").
- Both partners are captured symbol-shaped (a partner stated as an identifier only drops). Kinases and
  phosphatases are read together as an enzyme acting on the substrate.
- TRAP (shell, not code): a backtick inside a double-quoted --message runs command substitution; keep the
  revision message free of backticks or single-quote it.
- Ledger: proposal P-165, revision B-167, evaluation.

B-166: msigdb c2.cp.wikipathways + c6.all (oncogenic signatures) -> +2 relations, +189 sets.
- Two more symbol files via the well-worn msigdb pattern; MSIGDB totals 28,804 sets. Does NOT move the diff.
- DEFERRED (inspected, not one turn): hormone2cell (a workbook with ~25 sheets, several 50k-258k rows; the
  core hormone-to-cell tables would each need an asset) and phosphatome (its .xlsx is INSIDE a zip; the xlsx
  decoder has no inner-member extraction - add one, mirroring headered_text's `_extracted`, to unlock it).
- Remaining symbol files (each ~+1): c2.all, c2.cp, c3.all, c3.mir.*, c3.tft.gtrd, c4.all, c4.cm, c5.all,
  c5.go, c7.all, c7.vax, c8.all.
- Ledger: proposal P-164, revision B-166, evaluation.

B-165: wojtowicz2020, a PPI screen workbook -> +1 relation, 142 INTERACTS_WITH edges.
- Physical-interaction lane (like ccmap): read the pairs the screen calls bound in BOTH orientations
  (binding_bothorientations='yes'); a row predicate filters, and a symbol-shaped regex capture drops a
  construct partner (the bare capture is the key so a null row drops - the prefixed-key trap).
- Does NOT move the differential: the 142 HGNC-HGNC pairs are not in the export's covered set.
- Ledger: proposal P-163, revision B-165, evaluation.

B-164: celltypist, a cell-type atlas workbook -> +1 relation, 294 annotations.
- ANNOTATION lane (like panglaodb): a marker gene (HGNC) HAS_ANNOTATION a cell type. The marker list is
  one cell; a private stage splits it (split_text ", ") and expands. Does NOT move the differential.
- The atlas states a CELL-ONTOLOGY id, but the graph does not publish that vocabulary, so the id is NOT
  carried as a term (a stated vocabulary identifier MUST resolve to a published term - trap 10).
- Ledger: proposal P-162, revision B-164, evaluation.

B-163: rhea, reaction participants -> +1 relation, 404,524 annotations.
- The graph holds no REACTION entity, so a reaction a protein takes part in is carried as an ANNOTATION on
  the protein (UNIPROT), keyed by the accession, the reaction and its direction. Does NOT move the diff.
- Largest single-source addition so far (404k annotations / 404k edges). Build 4:40, pytest 6:00.
- Ledger: proposal P-161, revision B-163, evaluation.

B-162: msigdb c2.cp.pid (PID pathways) + h.all (hallmarks) -> +2 relations, +50 sets.
- Two more symbol files via the well-worn msigdb pattern; MSIGDB totals 28,615 sets. Does NOT move the diff.
- INVESTIGATED AND REJECTED this turn (do not re-check): topdb (its ID is a UniProt ENTRY NAME such as
  ADA2C_HUMAN and the file states no accession, so an annotation would be an island), and 3did_dmi (its
  entities are Pfam domains and peptide motifs, which the graph does not hold as molecules).
- Remaining symbol files (each ~+1): c2.all, c2.cp, c2.cp.wikipathways, c3.all, c3.mir.*, c3.tft.gtrd,
  c4.all, c4.cm, c5.all, c5.go, c6.all, c7.all, c7.vax, c8.all.
- Ledger: proposal P-160, revision B-162, evaluation.

B-161: alliance, gene ortholog pairs -> +1 relation, 153,492 annotations.
- ANNOTATION lane: a human gene (HGNC) HAS_ANNOTATION an ALLIANCE node carrying the ortholog symbol and
  species. Orthology is NOT an identity link (a different gene in another species). Does NOT move the diff.
- TRAP (2 build cycles): (1) the reader normalises camelCase headers with NO separator:
  Gene1SpeciesName -> `gene_1_speciesname` (NOT gene_1_species_name), AlgorithmsMatch -> `algorithmsmatch`,
  IsBestScore -> `isbestscore`. (2) A column whose value beyond the sniffer's 20,480-row sample differs
  from the detected type ("Yes_Adjusted" in a BOOLEAN column) needs `all_varchar=true`.
- Ledger: proposal P-159, revision B-161, evaluation.

B-160: psite_bp (PhosphoSitePlus kinase-substrate OWL) -> +2 relations, 8,888 MODIFIES pairs.
- DECODER: modules/xml_attributes.py now matches a declared attribute by LOCAL NAME, so a document can read
  namespaced attributes (rdf:ID, rdf:resource). Backward compatible (existing attrs are unqualified).
- The export names each molecule by a reference, inline OR by a resource ref to a shared definition. The
  graph reads the ProteinReference table (ID -> uniprot) and the catalysis rows, names each endpoint's
  reference in a private stage, and resolves with TWO joins. The naming rule Protein_N <-> po_N holds for
  every Protein definition (verified), so the reference id is derived from the endpoint id.
- TRAP (1 build cycle): regex_capture emits `regexp_extract(text, pattern, 1)`, so the pattern MUST carry a
  capturing group; a pattern without one returns '' silently.
- TRAP: a source relation field whose source column is uppercase (header "ID") needs
  `field(name="ID")` AND the identity must name the OUTPUT ("ID"), not the attribute.
- Does NOT move the differential: the enzyme-substrate accession PAIRS stay 13,034/21,119 (61.7%); 4,828 of
  the new pairs are in the export but were already covered by the existing psite_kin source.
- Ledger: proposal P-158, revision B-160, evaluation.

B-159: msigdb c2.cgp (perturbations) + c4.cgn (cancer modules) -> +2 relations, +3,811 sets.
- Two more symbol files via the well-worn msigdb pattern; MSIGDB totals 28,565 sets. Does NOT move the
  differential.
- Remaining symbol files (each ~+1): c2.all, c2.cp, c2.cp.pid, c2.cp.wikipathways, c3.all, c3.mir.*,
  c3.tft.gtrd, c4.all, c4.cm, c5.all, c5.go, c6.all, c7.all, c7.vax, c8.all, h.all.
- Ledger: proposal P-157, revision B-159, evaluation.

B-160 NOTE (psite_bp DONE - see B-160; the earlier investigation): the OWL uses BioPAX intra-document
REFERENCES heavily - a controller is often `<controller rdf:resource="#Protein_637"/>`, and a Protein's
entityReference is itself a resource ref to a ProteinReference. Resolving these needs (a) the xml
decoder to match attributes by LOCAL NAME (rdf:ID / rdf:resource) and (b) a 2-3 level lookup
(controller ref -> Protein -> ProteinReference -> UniProt). Only ~316 of 21,837 catalyses resolve with a
single-level lookup, so this is NOT a one-turn source; it needs a dedicated decoder capability
(intra-document reference resolution). It remains the best remaining candidate to move the enzyme-substrate
differential (the export's enzsub is PhosphoSite-derived).

B-158: complex_portal mouse + rat -> +2 relations, +872 complexes and +3,350 CONTAINS edges.
- Same reader as B-157 (xml_attributes, member glob "Mus_musculus/*.xml" / "Rattus_norvegicus/*.xml"). The two
  new source relations UNION into the existing complex_portal_members relation, so ONE derived relation, one
  binding and one pair of sides cover all three species. The source directory is now fully read.
- COMPLEXPORTAL totals 3,312 complexes / 12,917 memberships. Does NOT move the differential.
- Ledger: proposal P-156, revision B-158, evaluation.

B-157: complex_portal -> +1 relation, 2,440 complexes and 9,567 CONTAINS edges.
- A BIG source: one PSI-MI XML document per complex inside the human zip. Read via xml_attributes with a
  `member` GLOB ("Homo_sapiens/*.xml"), which states the source document each row came from - so the
  complex is keyed by its document name (the resource names the file after the complex). The interactor's
  primaryRef gives the UniProt. Reuses the CONTAINS lane (like corum): add two side stages to
  complex_molecules/_sides.py and a new binding.
- The complex ACCESSION is NOT at a fixed position among the document's secondaryRefs (positions 1..191
  observed), so it is NOT read; key by document name instead. (memorised: do not try xref/secondaryRef[2].)
- UNREAD within the source: the Mus_musculus and Rattus_norvegicus zips (same reader, different member glob).
- Does NOT move the differential (COMPLEXPORTAL to UNIPROT, cross-namespace).
- Ledger: proposal P-155, revision B-157, evaluation.

B-156: zhong2015, a census of cancer-associated molecules -> +1 relation, 467 annotations.
- ANNOTATION lane (cf. gutmgene/li2012): the gene (HGNC) HAS_ANNOTATION a ZHONG2015 node carrying the
  census's class code. Does NOT move the differential.
- TRAP (1 build cycle): the header "entrezID" normalises to `entrezid` (NO letter/digit boundary inside),
  not `entrez_id`; a declared field must use the reader's exact normalisation. The check error lists the
  exposed names, so read it.
- Ledger: proposal P-154, revision B-156, evaluation.

B-155: gutmgene, a gut-microbiota to host-gene resource -> +1 relation, 1,307 annotations.
- ANNOTATION lane (cf. li2012): the host gene (ENTREZ) HAS_ANNOTATION a GUTMGENE node carrying the microbe and
  the direction. Keying the gene by Entrez keeps human from mouse (the resource states both).
- TRAP (1 build cycle): the headered reader's DEFAULT DELIMITER IS TAB; a comma CSV needs `delimiter=","`
  or the sniffer fails with "not possible to automatically detect the CSV parsing dialect".
- TRAP: one row carries a malformed byte (0xa8); `ignore_errors=true` + `strict_mode=false` keeps every row.
  (Do NOT add null_padding - it conflicts with the parallel scanner when the file quotes newlines.)
- Does NOT move the differential (annotation, ENTREZ-keyed).
- Ledger: proposal P-153, revision B-155, evaluation.

B-154: encode, an ENCODE factor-to-microRNA network -> +1 relation, 1,629 REGULATES edges.
- A headerless, space-delimited file of three positional tokens: ENDPOINT, a tag, ENDPOINT. The tag
  (TF-miRNA) or (miRNA-TF) says which endpoint is the factor. Two private stages (one per order, with a
  .where) name left=HGNC:factor and right=MIRNA:microRNA, then union; README pattern: asset(header=false,
  auto_detect=false, delimiter=" ") + source relation + stage package.
- Layer: HGNC to MIRNA regulation (like transmir). Does NOT move the differential.
- MIRNA namespace caveat: encode spells 'hsa-miR-*' while transmir spells 'hsa-mir-*', so the same
  microRNA can be two molecules (already noted for transmir).
- Ledger: proposal P-152, revision B-154, evaluation.

B-153: ccmap, a curated cell map -> +1 relation, 2,010 INTERACTS_WITH edges.
- The edge table is a zip member read as headered-text (properties member = the inner name). A declared
  predicate keeps INTERACTION_TYPE='INTERACTS_WITH' and drops a partner left NOT_SPECIFIED.
- CASE: the map spells symbols inconsistently (Notch3 / Akt1 / NOTCH3), so the relation RAISES each symbol
  with project.expression.upper.upper(...) before prefixing HGNC: (the one place the graph changes case).
- Does NOT move the differential: expanded symbol numerator 42,418 -> 42,419 (+1).
- UNREAD: the sibling NODE table (nodes__cell-map-node-attributes.txt.zip) is not yet read; its symbols are
  also inconsistently cased and duplicate (Axin1 and AXIN1), so it was left for a later pass.
- Ledger: proposal P-151, revision B-153, evaluation.

B-152: wang, a curated human signalling network -> +2 relations, 62,937 REGULATES edges.
- SEVENTH differential-moving source, a little: as-stated symbol numerator 28,014 -> 28,062 (+48). The
  rounded reading stays 33.4%; expanded 70.7% (its export denominator is volatile).
- ONE FILE, TWO TABLES: the node table's header is line 43, the link table's is line 6635. Read as two
  assets over the same file: skip=42 + a declared `where` (function column non-empty) for nodes; skip=6634
  for links. The link rows parse under the node header but the predicate drops them.
- TRAP: the node header "Node Number in the  network" normalises to `node_number_in_the_network`, NOT
  `node_number`; the reader exposed the source names and the fix was to declare the normalised name.
- Ledger: proposal P-150, revision B-152, evaluation.

B-151: msigdb BioCarta + transcription-factor-target collections -> +2 relations, +1,128 sets.
- Two more symbol files from the SAME archive; MSIGDB totals 24,754 sets. Does NOT move the differential.
- Remaining symbol files (each ~+1 by the same pattern): c2.all, c2.cgp, c2.cp.pid/wikipathways, c3.all/
  c3.mir.*, c4.all/c4.cgn/c4.cm, c5.all/c5.go, c6.all, c7.all/c7.vax, c8.all.
- Ledger: proposal P-149, revision B-151, evaluation.

B-150 (last turn): msigdb GO cellular-component + positional collections -> +2 relations, +1,305 sets.
- Two more symbol files from the SAME archive; MSIGDB totals 23,626 sets. Does NOT move the differential.
- Remaining symbol files (each ~+1 by the same pattern): c1.all done, c2.all, c2.cgp, c2.cp.biocarta/pid/
  wikipathways, c3.all/c3.mir.*/c3.tft.*, c4.all/c4.cgn/c4.cm, c5.all/c5.go, c6.all, c7.all/c7.vax, c8.all.
- Ledger: proposal P-148, revision B-150, evaluation.

B-149 (last turn): msigdb GO molecular-function + phenotype collections -> +2 relations, +525,007 memberships.
- Two more symbol files from the SAME archive; MSIGDB totals 22,321 sets / 2,252,768 memberships. Does NOT
  move the differential.
- Remaining symbol files in the archive (each ~+1 by the same pattern): c5.go.cc, c5.go.all, c1.all,
  c2.cp.biocarta/kegg/pid/wikipathways, c2.cgp/c2.all, c3.cp/c3.mir/c3.tft, c4.cgn/c4.cm, c7.vax, c8, etc.
- Ledger: proposal P-147, revision B-149, evaluation.

B-148 (last turn): dorothea_git, the full transcription-factor regulon -> +1 relation, 1,019,220 REGULATES edges.
- SIXTH differential-moving source: symbol expanded 70.5% -> 70.7% (HGNC to HGNC). Read via the rdata
  decoder (entire_database: tf, target, mor, confidence, evidence flags, pubmed_id). mode from mor.
- TRAP: a pair stated at TWO confidence levels produced two edges with one key (3,620 DUPLICATE edge keys).
  The confidence must be part of the build_key AND the identity. Recurring lesson (cf. B-140 alzpathway):
  a build_key must distinguish every edge a binding emits, even ones differing only in a carried value.
- Ledger: proposal P-146, revision B-148, evaluation.

B-147 (last turn): msigdb Reactome + immune-signature collections -> +2 relations, +945,713 memberships.
- Two more symbol files from the SAME archive, read as MSIGDB pathways (totals 15,512 sets / 1,727,761
  memberships). Does NOT move the differential.
- The msigdb pattern is now well-worn: asset (gmt, member = the inner file) + source relation + a stage in
  the msigdb_members package + a union line. Each remaining symbol file is ~+1.
- Ledger: proposal P-145, revision B-147, evaluation.

B-146 (last turn): li2012, predicted phosphotyrosine writers -> 15,222 annotations.
- Read the predicted-set sheet (xls, sheet "File S2", skip 1) as an ANNOTATION about the substrate
  (UNIPROT), value = the predicted writer. The writers mix genes and kinase GROUPS, so the writer is the
  annotation's VALUE, not a keyed gene - this sidesteps the family-keying problem. The substrate accession
  and position share one cell ("P11362/307"), split with before_separator("/")/after_separator("/").
- Does NOT move the differential. File S1 (literature set) and S3/S5 (family tables) are unread.
- Ledger: proposal P-144, revision B-146, evaluation.

B-145 (last turn): macrophage, a curated cell-map -> 646 INTERACTS_WITH edges; xls reader gained 2 options.
- DECODER: modules/xls.py gained `header_names` (a declared header replaces a sheet's repeated/blank header)
  and `where` (a declared row predicate), mirroring the delimited reader.
- Read the BINDING rows only (the map also states phosphorylation/activation/... which no single edge fits).
- TRAPS (3 build cycles): (1) the xls reader did not apply `where` - now it does; (2) `value_expression(p).append(x)`
  with x NULL yields p (concat treats NULL as ""), so a key prefixed with "HGNC:" is NEVER null and group_by
  does NOT drop it - key by the BARE captured symbol so a null match drops, and add the prefix in a field;
  (3) crisp reminder: regex_capture needs `.alter_rows().drop_null()` on a nullable source field.
- Ledger: proposal P-143, revision B-145, evaluation.

B-144 (last turn): pro, the protein ontology -> 242,092 OBO:PR: term nodes.
- The reasoned OBO bundles MANY vocabularies (HGNC, CHEBI, NCBI gene, Araport, MGI, ...); reading it
  unfiltered would collide with the graph's existing CHEBI: etc. term nodes. Fix: a declared row predicate
  `term_id LIKE 'PR:%'` reads only this ontology's own namespace (the mondo/chemont pattern).
- Does NOT move the differential. The 494,864-row promapping (PR to HGNC/NCBIGene/UniProt/...) is UNREAD:
  its rows are PR->other, and PR is not a molecule namespace, so it is NOT a clean identity lane (and
  emitting OBO:PR: as a molecule would collide with these term nodes).
- Ledger: proposal P-142, revision B-144, evaluation.

B-143 (last turn): msigdb GO biological-process + KEGG collections -> +2 relations, +633,008 memberships.
- Two more symbol files from the SAME archive, read as MSIGDB pathways (totals 10,640 sets / 782,048
  memberships). Does NOT move the differential (HGNC -> MSIGDB, cross-namespace).
- PHILOSOPHY TRAP: a test forbids importing a Stage OUTSIDE its package. The two stages first lived in their
  own packages (msigdb_go_bp_members, msigdb_kegg_members) and msigdb_members/relation.py imported them -
  FAILED. Fix: keep the collection stages IN the msigdb_members package. RULE: a Stage lives in the package
  of the relation that unions it.
- Other collections remain unread (c1.all, c3.tft, c4.*, c6, c7.*, c8, c2.cp.reactome, ...): each is a new
  asset + source relation + a stage in msigdb_members (cheap +1 each).
- Ledger: proposal P-141, revision B-143, evaluation.

B-142 (last turn): adrecs drug_information (xlsx) -> 11,836 IDENTIFIED_AS links.
- The cross-reference table of the same resource: BADD mapped to DrugBank, PubChem, MeSH, KEGG, TTD (five
  links per drug). Five identity stages in molecule_identity/_links.py (each filters a cell that states no
  value with a shared `_stated` helper), unioned into molecule_identity. Connects the BADD drugs onto the
  systems the graph carries. Does NOT move the differential.
- A NOTE on the identity lane: an xlsx source needs its OWN asset (an asset has one format), so a resource
  with a gz file and an xlsx needs two assets.
- Ledger: proposal P-140, revision B-142, evaluation.

B-141 (last turn): adrecs, a curated adverse-reaction resource -> 809,346 annotations.
- Read as an annotation about the drug (label "adverse reaction", value the term name), keyed by a NEW
  system BADD. The term is the resource's own vocabulary (unpublished), so the annotation carries no term.
  Does NOT move the differential. The drug_information xlsx of the SAME source (BADD to DrugBank/PubChem/...
  cross-references) is UNREAD - a good identity-lane addition next.
- Ledger: proposal P-139, revision B-141, evaluation.

B-140 (last turn): alzpathway + arn, two curated UniProt-pair interaction sets -> +2 relations, 201 edges.
- FIFTH differential-moving source (first on the ACCESSION reading): both ends are UniProt, so the accession
  pairs reading counts them: accession expanded 39.3% -> 39.4%.
- TRAP (edge-key uniqueness): an edge keyed only by (pair, source) produced 3 DUPLICATE edge keys because a
  pair stated under TWO references yields two edges with the same key. Fix: include the reference in the
  build_key. LESSON: a build_key must distinguish every edge a binding emits, even ones that differ only in
  a property.
- TRAP: a source field appended in a Stage/binding is NULLABLE - `value_expression(...).append(row.field)`
  raises at runtime ("expression input has logical type NullableType") and pyright flags it; use
  `.alter_rows().drop_null()` or `.default_to("")`.
- Ledger: proposal P-138, revision B-140, evaluation.

B-139 (last turn): gene2ensembl, a genome authority cross-reference -> 87,588 IDENTIFIED_AS links.
- Read into the IDENTITY lane: a stage emitting ENSEMBL -> ENTREZ, unioned into molecule_identity. The file
  is 302MB gz and mixes organisms; a declared row predicate `tax_id = '9606'` reads the human slice. The
  predicate uses the DECLARED name (the executor aliases raw columns to declared names BEFORE the WHERE).
  Build only +0.1 min (duckdb pushes the filter down). Does NOT move the differential.
- The identity lane remains the cheapest: another identity table adds a stage + a union only.
- Ledger: proposal P-137, revision B-139, evaluation.

B-138 (last turn): intogen, an integrated cancer-driver resource -> 2,080 gene annotations.
- Read the compendium file INSIDE the shipped archive (the headered-text reader already supported a zip
  member; this turn USED it, it did not add it - see F-51). The extracted file defeats the dialect sniffer:
  needs strict_mode=false + ignore_errors=true + null_padding=true. Does NOT move the differential.
- Annotation about the gene: label "cancer driver", value the cancer type, keyed gene+cancer+role.
- LEDGER CORRECTION F-51: the intogen proposal/evaluation overstate a decoder change; the archive-member
  capability pre-existed. Recorded rather than left.
- Ledger: proposal P-136, revision B-138, evaluation.

B-137 (last turn): ipi, an identifier authority cross-reference -> 86,754 IDENTIFIED_AS links.
- Read into the IDENTITY layer (molecule_identity): a stage emitting source_symbol IPI -> canonical_symbol
  UNIPROT, unioned into the molecule_identity relation. Connects the IPI molecules the graph carries (from
  almen2009) onto UniProt. Does NOT move the differential (identity links are a separate measure).
- Pattern for ANY new identity source: a Stage in molecule_identity/_links.py with fields link_key,
  source_symbol, canonical_symbol, then a union in molecule_identity/relation.py. The binding already exists.
- Ledger: proposal P-135, revision B-137, evaluation.

B-136 (last turn): compleat, a text-mined predicted-complex resource -> 9,703 complexes, 91,724 CONTAINS edges.
- Read a HEADERLESS delimited file by POSITION (header=false, all_varchar, null_padding) with the columns
  declared in order; only complex_id (0), name (3) and members (11, space-separated ENTREZ) are used.
- TRAP: some values contain LITERAL double quotes, so the sniffer rejected a value as an open quote.
  Fix: properties quote="none" AND escape="none" (the reader emits `quote = ''`). Cost two build cycles.
- Does NOT move the differential. Members keyed ENTREZ (a namespace the graph already has).
- Ledger: proposal P-134, revision B-136, evaluation.

B-135 (last turn): mrclinksdb mouse files -> +2 relations, +883 edges (MrLinkDB total 1,889).
- The mouse receptor + transporter files, read the same way as the human ones (HMDB metabolite to UNIPROT
  protein) and stacked into the same mrclinksdb_links relation. Does NOT move the differential.
- UNREAD in this dir: metabolite_cell (metabolite to cell type - not a molecule pair; needs a role/annotation
  layer, not attempted).
- Ledger: proposal P-133, revision B-135, evaluation.

B-134 (last turn): mrclinksdb, a curated metabolite-protein resource -> +2 relations, 1,006 INTERACTS_WITH edges.
- Read the two human files (receptor links, transporter links) as physical interactions: metabolite keyed
  HMDB to protein keyed UNIPROT. Does NOT move the differential. HMDB molecules already existed (refmet).
- TRAP: a Stage's definition identity must name the STAGE's outputs, not the source fields it reads
  (ReceptorLinkRows identity had to be metabolite_key/protein_key, not mrid).
- The mouse files and the metabolite-cell file are UNREAD.
- Ledger: proposal P-132, revision B-134, evaluation.

B-133 (last turn): cancerdrugs_db, a curated cancer-drug list -> 6,155 TARGETS edges, 328 DRUGBANK molecules.
- Read as the drug-target layer: drug keyed DRUGBANK (matched from the link text with regex_capture), targets
  keyed HGNC (the semicolon cell expanded and kept only where the entry is a gene symbol; group_by drops null
  keys). New DRUGBANK molecule namespace. Does NOT move the differential.
- TRAP: an inline `split_text(...).alter_rows().expand()` INSIDE a group_by key is not plannable
  ("expansion scope was not planned"). The expansion belongs in a Stage; the relation then groups the stage.
- Ledger: proposal P-131, revision B-133, evaluation.

B-132 (last turn): msigdb, a curated gene-set collection -> 2,982 sets, 149,040 PARTICIPATES_IN edges.
- DECODER: modules/gmt.py now reads a NAMED ZIP MEMBER (a new `member` property), the same capability the
  delimited and ontology readers have. Read `c2.cp.v7.5.1.symbols.gmt` from the shipped archive.
- Pathway name = the set identifier (the file's 2nd column is a web page, not a name); genes keyed HGNC.
  Does NOT move the differential (HGNC -> MSIGDB, cross-namespace).
- The zip has ~65 gene-set files; only c2.cp is read. Other collections (h.all, c5.go.*, c7.*) are
  cheap extra relations for later turns.
- Ledger: proposal P-130, revision B-132, evaluation.

B-131 (last turn): humap, an integrated complex resource (two releases) -> 22,291 complexes, 106,273 CONTAINS edges.
- Read hu.MAP2 + hu.MAP3 (delimited) as complexes (namespace HUMAP), parallel to the havugimana pipeline;
  subunit lists split by space. Does NOT move the differential.
- TRAP (headers): a camelCase header with NO separator normalises by lowercasing only: `ComplexConfidence`
  -> `complexconfidence`, NOT `complex_confidence`. The declared field name must match this (the header
  normaliser splits on non-alnum and letter/digit boundaries, not camelCase). This cost one build cycle.
- Ledger: proposal P-129, revision B-131, evaluation.

B-130 (last turn): connectomedb, an integrated ligand-receptor database -> 3,550 LIGAND_RECEPTOR edges.
- FOURTH differential-moving source: symbol pairs any relation 33.1% -> 33.4%, complexes-expanded 70.1%
  -> 70.5%. LIGAND_RECEPTOR is HGNC -> HGNC (same namespace), so the differential counts it.
- 45,768 rows across organisms; the human pair is keyed after stripping the alias list
  (`before_separator(" (")`) and dropping the empty and "no human ortholog" cells; the ortholog rows that
  map to the same human pair collapse to one. Distinct human pairs ~3,550.
- Ledger: proposal P-128, revision B-130, evaluation.

B-129 (last turn): pfocr chemical gene-set file -> 168,334 chemical memberships; pathways now keyed from both files.
- Added the chemical member to the Pfocr asset, pfocr_chemical_sets, pfocr_chemical_members (member case
  normalised with the `upper` operation: `chebi:NNN` -> `CHEBI:NNN`), pfocr_chemical_molecules, the
  pfocr_chemical_participates_in binding, and pfocr_pathways.
- IMPORTANT TRAP: the framework dedups NODE records WITHIN a binding, NOT across two bindings. Emitting
  the PFOCR pathway node from BOTH the gene and chemical bindings gave 22,204 DUPLICATE node keys. Fix:
  key the pathway record from ONE relation (pfocr_pathways) = gene members UNION chemical-only members
  (anti-join: chemical members LEFT JOIN distinct gene keys, keep the null-right rows). Do NOT bind the
  same node key space from two bindings.
- Sub-traps: a grouped shape's keys are under `.by` (flat access fails); a join result is a
  LeftJoinedShape, so project it to the union shape with a Stage before unioning.
- Ledger: proposal P-127, revision B-129, evaluation.

B-128 (last turn): pfocr, a pathway-figure gene-set resource -> 62,066 pathways, 530,824 PARTICIPATES_IN edges.
- Read the gene GMT through the existing GMT decoder (mirrors kegg_pws: asset + source relation + members
  stage/relation + molecules relation + pathway node binding + participates_in binding). Genes keyed by
  ENTREZ. Does NOT move the differential (ENTREZ -> PFOCR, cross-namespace). The biggest single addition
  recently: +63,069 nodes / +530,824 edges.
- The CHEMICAL GMT in the same source (chemical_gmt__...chemical-gmt-Homo_sapiens.gmt) is UNREAD; it maps
  figures to chemicals (likely ChEBI) - a later turn can add it as a second source relation.
- The remaining .xls sources decodable but UNREAD: li2012 (PTM sites), kirouac2010 (gene sets), macrophage
  (needs a symbol filter / explicit header), wang.
- Ledger: proposal P-126, revision B-128, evaluation.

B-127 (last turn): almen2009, a curated human-proteome classification -> 6,717 annotations + 6,717 IPI molecules.
- Read through the legacy-XLS reader (sheet `Data`, header row 0). Annotation about the protein, keyed by
  a NEW key system IPI (the resource's interaction-partner identifier). label "protein class", value the
  main class (Receptors/Transporters/Enzymes/...). Does NOT move the differential.
- macrophages (a curated HGNC interaction table) was REJECTED as a clean molecule source: its partner
  column mixes gene symbols with complex/family pseudo-names ("NFKB Complex (RELA:NFKB1(p50)",
  "(E3 Ligase (HECT))") and 93 empty partner-2 rows, so it cannot be keyed as HGNC without a symbol
  filter. Its header is also two-row with duplicate/empty names (duckdb cannot read it as-is).
- The remaining .xls sources decodable but UNREAD: li2012 (PTM sites), kirouac2010 (gene sets),
  macrophage (needs a symbol filter / explicit header), wang (messy layout).
- Ledger: proposal P-125, revision B-127, evaluation.

B-126 (last turn): havugimana, a predicted-complex set -> 622 complexes, 3,205 CONTAINS edges.
- Read through the legacy-XLS reader (sheet `Predicted_complexes`, TWO header rows skipped: `skip=2`). The
  complex id is column 0, the subunit list is column 2 (`Co-complex membership_UniProtKB AC`,
  comma-separated, all clean 6-char accessions). Built a PARALLEL complex pipeline (havugimana_members +
  havugimana_molecules namespace HAVUGIMANA) rather than generalising the corum one; added
  HavugimanaMolecules to the molecules relation union.
- Does NOT move the differential (CONTAINS is HAVUGIMANA -> UNIPROT, cross-namespace).
- The other .xls sources decodable but UNREAD (queued): li2012 (PTM sites with writers/readers),
  almen2009, kirouac2010, macrophage, wang.
- Ledger: proposal P-124, revision B-126, evaluation.

B-125 (last turn): mirecords, a validated microRNA-target set -> 2,425 POST_TRANSCRIPTIONALLY_REGULATES edges.
- Read through the legacy-XLS reader (sheet `miRecords_20130427`), restricted to human/mouse/rat to match
  the graph scope. Fields: Pubmed_id, Target gene_species_scientific, Target gene_name, miRNA_mature_ID,
  miRNA_regulation (normalised header names). A derived relation renames them to mirna_symbol/gene_symbol/
  action_mode/pmid, then a binding and two molecule sides on the EXISTING post-transcriptional layer.
- Does NOT move the differential: MIRNA -> HGNC is cross-namespace.
- The other .xls sources decodable but UNREAD (queued): havugimana (complexes), li2012 (PTM sites),
  almen2009, kirouac2010, macrophage, wang.
- Ledger: proposal P-123, revision B-125, evaluation.

B-124 (last turn): matrisome + kinome, two legacy Excel workbooks -> 1,068 + 620 annotations.
- NEW DECODER modules/xls.py: a from-bytes legacy Excel reader (OLE2 compound document + BIFF records:
  SST with CONTINUE, RK/NUMBER/LABELSST/LABEL/FORMULA cells; a sheet chosen by NAME or INDEX; a `skip`).
  Registered in manifest.py. THIS UNLOCKS the whole .xls family still unread: havugimana, li2012,
  almen2009, kirouac2010, macrophage, mirecords, wang.
- matrisome (MasterList_Hs: Division/Category/Gene Symbol/...) and kinome (Sheet1: Name/Group/Family/
  Subfamily/...) read as annotations about the gene (HGNC), value joins two fields with ` / `.
- Traps hit: pyright needs a typed dataclass for the directory entries (dict[str, object] fails);
  use `.default_to("")` (NOT `.alter_rows().drop_null()`) when a value CONCATENATES a nullable field,
  since drop_null would drop the whole row.
- Shell trap: an apostrophe inside a SINGLE-quoted `--result` JSON breaks the command; the proposal
  rationale is in DOUBLE quotes so its apostrophes are fine.
- Ledger: proposal P-122, revision B-124, evaluation.

B-123 (last turn): humancellmap, a proximity-labelling prey list -> 4,424 localization annotations.
- Read as an annotation about the protein (label "subcellular localization", value the
  multi-localization field), keyed by GENE SYMBOL (HGNC). Clean TSV, no new decoder. Does NOT move
  the differential (an annotation is a molecule-to-node edge).
- The resource states TWO localization fields from two methods; the graph reads the multi-localization
  one and records the other as a limitation.
- Ledger: proposal P-121, revision B-123, evaluation.

B-122 (last turn): collectri2, a combined transcription-factor regulome -> 230,408 REGULATES edges.
- THIRD consecutive differential-moving source: symbol pairs any relation 32.5% -> 33.1%, complexes-expanded
  69.2% -> 70.1%. Headered-text with ONE leading provenance line (skip=1) then the `#ID` header (normalises
  to `id`); `all_varchar` reads the sign column as text. sign: weight 1/-1 -> activation/repression.
- distinct from the already-read `collectri` v1 (43,536 rows); this is the v2 regulome (230,408 pairs).
- Ledger: proposal P-120, revision B-122, evaluation.

B-121 (last turn): dorothea, a transcription-factor regulon resource -> 454,504 REGULATES edges.
- SECOND consecutive differential-moving source: symbol pairs any relation 32.4% -> 32.5%,
  complexes-expanded 69.0% -> 69.2%. Read via the RDATA decoder (columns tf, target, mor, confidence).
- DECODER ADDED: modules/rdata.py gained an `all_varchar` option so a numeric column (mor, 1.0/-1.0) can
  be carried as the resource wrote it; the derived relation maps it to activation/repression words.
- DUPLICATE NOTE: sources/dorothea_git ships the SAME dorothea_hs.rda (identical size) plus an
  entire_database.rda and a mouse file; reading `dorothea` covers the shared object. dorothea_git is a
  later candidate (its entire_database adds the full confidence range and mouse).
- Ledger: proposal P-119, revision B-121, evaluation.

B-120 (last turn): inweb, an integrated human interactome -> 883,356 INTERACTS_WITH edges. THE FIRST
SOURCE THIS SESSION (beyond the earlier differential-moving batch) WHOSE ADDITION MOVED THE DIFFERENTIAL:
symbol pairs any relation 32.2% -> 32.4%, complexes-expanded 67.8% -> 69.0%. Read via the RDATA decoder
(serialised R data frame: Gene1, Gene2, Score, Source). Contributed by InWeb_IM 612,470 and InWeb3 270,886.
- A DIGIT-ADJACENT field name trap: the Python attribute `gene1` becomes external `gene_1` by snake_case,
  so declare `field(name="gene1")` to match the reader's normalisation of the file column `Gene1`.
- A nullable-before-append trap: `.append(row.source)` fails pyright when `source` is nullable; use
  `.default_to("")` in the group_by.
- Ledger: proposal P-118, revision B-120, evaluation.

B-119 (last turn): panglaodb, a cell-type marker resource -> 7,851 gene annotations.
- Read as an annotation about the gene (label "cell type marker", value the cell type), human rows
  only (species LIKE '%Hs%'); the cell type is the resource's own name with no published vocabulary,
  so no term. Clean TSV, no new decoder. Does NOT move the differential.
- Ledger: proposal P-117, revision B-119, evaluation.

B-118 (last turn): slc, a solute-carrier substrate workbook -> 24,810 vocabulary-linked annotations.
- Read as an annotation about the carrier, with the ChEBI term in the annotation's OWN term slot, but
  only where the graph publishes it: a LEFT JOIN against the chemical vocabulary enforces it, so the
  term gate passes and the 20 rows whose term is unpublished carry no identifier. This is the FIRST
  annotation source whose term is RESOLVED (diseases/cgc carried no term).
- The xlsx decoder reads a NAMED SHEET (property "sheet"); the data is on sheet3, not sheet1.
- Does NOT move the differential.
- Ledger: proposal P-116, revision B-118, evaluation.

B-117: phobius, the membrane-topology predictor output -> 20,350 protein annotations.
- Read as an annotation about the protein (label "transmembrane segments", value the count), keyed by
  UniProt accession; the annotation layer accepts a UNIPROT-keyed molecule side, not only HGNC. Clean
  TSV with a header, so no new decoder was needed.
- Does NOT move the differential.
- Ledger: proposal P-115, revision B-117, evaluation.

B-116: expasy, the enzyme commission nomenclature -> 8,503 EC terms, and a line-code reader.
- NEW DECODER modules/line_code.py: one row per code-labelled block separated by a terminator; a
  declared column takes the lines whose code names it, a repeating code joined. gz/bz2/xz/plain and a
  zip member. Registered in manifest.py. A general capability for the classic flat files.
- asset/expasy.py (record_end and code_width stated) + expasy_enzymes + the expasy_term binding.
  Terms are nodes; does NOT move the differential.
- The file's repeating codes (cross-references and activity) collapse into one value per record - a
  limitation the asset records.
- Ledger: proposal P-114, revision B-116, evaluation.

B-115: chemont, the chemical class vocabulary -> 4,825 terms, and an OBO zip-member capability.
- The OBO decoder now reads a NAMED MEMBER of a zip archive (a new `member` property), the same
  capability the delimited-text reader has. A vocabulary shipped inside an archive can now be read.
- asset/chemont.py (obo inside a zip) + chemont_terms + the chemont_term binding. Terms are nodes;
  does NOT move the differential.
- LIMITATION recorded: the vocabulary is readable but NOT yet linked to the graph's chemistry records
  (CHEBI entries carry a ChemOnt classification the graph does not read).
- Ledger: proposal P-113, revision B-115, evaluation.

B-114: reactome, a pathway database protein mapping -> 2,898 pathways, 144,589 edges.
- The human slice of the 118 MB mapping read positionally (no header, human scope). Mirrors the KEGG
  pathway pipeline: asset + source relation + reactome_member_keys stage + reactome_members +
  reactome_molecules (added to the Molecules union) + a pathway node binding + a PARTICIPATES_IN edge.
- Differential unchanged: a participation edge runs UNIPROT -> REACTOME, two key systems, so the
  differential pair reading (same-namespace pairs only) does not count it.
- Ledger: proposal P-112, revision B-114, evaluation.

B-113: swisslipids, the lipid chemistry resource -> identity links.
- Read as FOUR identity stages (CHEBI, LIPID MAPS, HMDB, InChI key) in a new
  relation/derived/molecule_identity/_swisslipids.py; the resource writes its InChI keys prefixed
  ("InChIKey=..."), which a regex strips.
- +779,123 SLM molecules; identity links total 1,745,246 (the graph's own measure). Does NOT move the
  differential: an identity link links two keys of one molecule and does not rewrite an edge key.
- TRAPS: (a) the file's extension does NOT name its compression and DuckDB mis-detected it as a
  single-line file until `compression=gzip` was stated - a new trap; (b) the structure columns defeat
  the sniffer, so quote/escape/strict/padding are stated.
- Ledger: proposal P-111, revision B-113, evaluation.

B-112: diseases, an integrated protein-disease knowledge set -> 7,008 gene-disease annotations.
- Read as an annotation about the gene (label "disease association", value the disease name); the file
  states no header, so it is read positionally. Does NOT move the differential.
- The disease identifier (DOID) vocabulary is not published by the graph, so the annotation carries no
  term - this keeps the term-resolution gate satisfied without inventing a vocabulary.
- Ledger: proposal P-110, revision B-112, evaluation.

B-111: vaquerizales2009, the transcription-factor census -> 1,834 gene annotations.
- Read as an annotation about the gene (label "transcription factor", value the census class); a new
  content type. Does NOT move the differential.
- TRAP that now recurs: several catalogue files DEFEAT the reader sniffer (a prose head, CRLF, ragged
  rows). The fix is to STATE the dialect: delimiter, quote "none", escape "none", strict_mode "false",
  null_padding "true". Same class as trap 5.
- Ledger: proposal P-109, revision B-111, evaluation.

B-110: acsn, a curated interaction map -> 36,221 INTERACTS_WITH edges.
- TWO source relations: a GMT name table (2,021 entities) and the pair table (10,464 rows). Each
  pair-table name is resolved through the name table to the genes it stands for; a family pair becomes
  the pairs of its members. The three-stage join mirrors netpath/mppi.
- The pair table is read POSITIONALLY (header false) because its header repeats a digit-named column
  ("INTERACTOR1"); a digit-named field's identity name is ambiguous under the framework's boundary rule.
- The interaction symbol reading moved: any relation 26,998 -> 27,066 (32.2%); expanded 67.5% -> 67.8%.
- Trap met: an asset member MUST be keyed by the RELATION's name (acsn_ppi_rows, not acsn_ppi), trap 1.
- Ledger: proposal P-108, revision B-110, evaluation.

B-109: lmpid, a domain-motif interaction resource -> 2,194 INTERACTS_WITH edges.
- asset/lmpid.py (flat XML records read by descendant text paths) + lmpid_records + lmpid_interactions
  + the lmpid_interacts_with binding + two UNIPROT molecule sides in interaction_molecules.
- Accession pairs 20,023 -> 20,035 (small: the export does not carry this resource's pairs).
- FINDING F-50 (a DEAD END, do not retry): the enzyme-substrate symbol gap is dominated by
  MIMP-attributed rows, but the shipped MIMP tab states NO KINASE for 3,651 of them (every MAPKAPK2
  row has an empty kinase field); only 890 rows name a kinase group. Re-reading the file cannot
  close it. Deepening MIMP is NOT the next move.
- Ledger: finding F-50, proposal P-107, revision B-109, evaluation.

B-108: phosnw, a high-resolution kinase-substrate network -> 4,417 MODIFIES edges.
- NEW DECODER modules/fasta_records.py: a header line followed by delimited body rows, the header
  emitted as the first column (gz/bz2/xz/plain). Registered in manifest.py. A general capability.
- asset/phosnw.py + phosnw_rows + phosnw_modifications + the phosnw_modifies binding + two HGNC
  molecule sides.
- The enzyme-substrate SYMBOL reading rose: pairs 75.4% -> 80.3%, triples 72.9% -> 80.4%.
- Path of that reading: 36.8% (B-105) -> 72.9% (B-106, symbol keying) -> 80.4% (B-108).
- Ledger: proposal P-106, revision B-108, evaluation.

B-107: cgc (cancer gene census) + domino (an interaction aggregator).
- cgc: one row per cancer gene, read as an ANNOTATION about the gene (758 nodes, 758 edges). A new
  content type. Does NOT move the differential (annotations are molecule-to-node edges).
- domino: a compressed MITAB read through the existing interaction_assertions pipeline; only +164 new
  consensus pairs, because it aggregates IntAct/DIP/MatrixDB, which the graph already reads. A lesson:
  an aggregator adds SUPPORT, not often new pairs.
- Trap: the MITAB gz's varying column count defeats the sniffer; `ignore_errors=true` reads ZERO rows
  SILENTLY (green build, empty source); `null_padding=true` is the fix (trap 5, now met 6 times).
- Ledger: proposal P-105, revision B-107, evaluation.

B-106: the symbol-keyed modification sites + phosphopoint.
- KEY INSIGHT: a source can be read in two key systems. B-105 keyed protmapper by ACCESSION; the
  export's SYMBOL triples are dominated by the same resource, so B-106 added a second derived relation
  and binding keyed by HGNC from the same rows (+31,039 MODIFIES edges).
- The enzyme-substrate symbol reading more than doubled: pairs 37.4% -> 75.4%, triples 36.8% -> 72.9%.
  The interaction symbol reading rose too (any relation 25,815 -> 26,997; expanded 65.4% -> 67.5%),
  because the differential counts HGNC pairs from ANY molecule edge.
- phosphopoint read for breadth (104): a kinase-substrate table keyed by symbol, read positionally
  because its header repeats a column name. +9,268 MODIFIES edges.
- Ledger: proposal P-104, revision B-106, evaluation.

B-105: protmapper, the normalised modification sites -> 37,028 MODIFIES edges.
- The asset reads a comma-delimited table inside a zip; the derived relation composes the residue as
  letter plus position and keys the edge by UniProt accession; two UNIPROT molecule sides.
- The enzyme-substrate differential moved most of all turns: accession pairs 31.4% -> 61.7%, accession
  triples 28.4% -> 55.5%. The interactions accession reading also moved (it counts UNIPROT pairs from
  any edge). Symbol readings unchanged.
- Found by the export-guided technique: the uncovered `sources` included ProtMapper/PhosphoSite_*
  (text-mined sites) at ~1,900 pairs - the enzyme-substrate axis, which no earlier turn had moved.
- Trap met again: declared field names must be the READER's normalisation of the header
  (CTRL_ID -> ctrl_id), trap 3.
- Ledger: proposal P-103, revision B-105, evaluation.

B-104: icellnet, the cell-cell communication resource -> 1,813 ligand-receptor edges.
- Each side is up to four ligand and five receptor subunit columns; the graph reads each side's
  non-empty columns as its members and pairs each ligand member with each receptor member, mirroring
  the CellChatDB reading. asset/icellnet.py + icellnet_pairs + the icellnet_members derived relation
  with two private member stages + the icellnet_ligand_receptor binding + two molecule sides.
- The differential moved: symbol pairs 30.7% (shared 25,740 -> 25,815), symbol expanded 65.3% ->
  65.4% (39,179 -> 39,281). Consensus and accession unchanged.
- TECHNIQUE now recorded: tally the export's `sources` column over the UNCOVERED pairs to pick the
  next source. It shows SIGNOR's complexes dominate the gap (already explained by F-43), then
  CellChatDB/CellPhoneDB (partly read), then ProtMapper/SPIKE, then ICELLNET (737) among the unread.
- Ledger: proposal P-102, revision B-104, evaluation.

B-103: mppi, the mammalian interaction database -> 1,514 accession-keyed edges.
- PSI-MI level 1: the participant's Swiss-Prot reference is inline, so the pair is read by descendant
  paths with no cross-entry join. The xml decoder now accepts an element identified only by its
  descendants (no attributes).
- asset/mppi.py + mppi_rows + mppi_interactions (UniProt-reference filter; the method identifier
  resolved against the MI vocabulary by a left join) + the mppi_interacts_with binding + two UNIPROT
  molecule sides.
- The accession reading moved for the FIRST time: shared 19,628 -> 19,632 (graph accession pairs
  721,454 -> 722,170). Small because the database records several mammals. Symbol readings unchanged.
- F-49: a source states a vocabulary identifier (MI:0044) the graph's MI vocabulary does not define;
  resolved by a left join, left unstated.
- Ledger: finding F-49, proposal P-101, revision B-103, evaluation.

B-102: cpdb, the interaction aggregation resource -> 527,652 physical-interaction edges.
- asset/cpdb.py (skip the free-text comment line; a symbol-shaped scope over the gene-name column) +
  the cpdb_pairs source relation + the cpdb_interactions derived relation that splits the packed
  gene-name list and keeps exactly-two lines + the cpdb_interacts_with binding + two molecule sides.
- 554,470 lines, 531,371 binary, 527,652 edges after dedup. The differential moved for the first time
  in six revisions: symbol pairs 30.5% -> 30.7%, symbol expanded 65.0% -> 65.3%.
- F-48: a row predicate must name the declared column, not the field's Python attribute.
- Ledger: finding F-48, proposal P-100, revision B-102, evaluation.

B-101: netpath_psimi, the NetPath PSI-MI export -> 2,114 physical-interaction edges.
- The four decoder capabilities above, added to modules/xml_attributes.py.
- asset/netpath_psimi_interactors.py and asset/netpath_psimi_interactions.py over the one archive;
  the netpath_interactor_rows and netpath_interaction_rows source relations; the netpath_interactions
  derived relation with the private netpath_first_rows/netpath_second_rows stages resolving each
  participant through its entry; the netpath_interacts_with binding; two molecule sides.
- 2,675 interactions read, 2,333 binary, 2,238 with both interactors human/mouse/rat, 2,114 edges
  after 173 duplicates collapse. All MI:0218 physical interaction; the term resolves to the published
  OBO:MI:0218 record.
- F-46: the export's identifiers are entry-local and every interaction states id=1, so the identity is
  positional (the entry), which the decoder now states as a context column.
- The differential did not move: NetPath is carried in a separate dataset of the same export, not in
  the `omnipath` curated dataset the comparison reads.
- Ledger: finding F-46, proposal P-99, revision B-101, evaluation.

B-100: mir2dis, the disease resource's microRNA-target pairs -> 691 edges.
- asset/mir2dis.py (prose header skipped, symbol-shaped target scope, ignore_errors for an undecodable
  byte, NO null_padding because the file quotes newlines) + mir2dis_rows + mir2dis_actions + an edge
  binding keyed with its own source marker + two side stages.
- All eight build attempts were declaration matters, none a reading matter.

B-99: ncRDeathDB, non-coding RNA actions on cell-death genes -> 3,021 edges.
- asset/ncrdeathdb.py (scan options for a ragged row and an undecodable byte sequence) + ncrdeath_rows
  + ncrdeath_actions (human/mouse/rat scope) + an edge binding keyed by RNA, gene, reference, effect
  AND source + two side stages.

B-98: Vesiclepedia, the second vesicle-cargo resource -> 29,399 human annotations.
- F-45: copying a binding from another source left the template's resource name inside a larger
  literal, so the new edges pointed at the OLD resource's annotation nodes (5,666 duplicate keys).
- TEMPLATE COPYING RULE: after copying a declaration, grep for every occurrence of the template's
  resource name, including inside longer strings, and check the binding purpose names the relation.

B-97: ExoCarta vesicle cargo -> 13,873 human annotations.
- F-44: the resource writes the kind of substance as both 'protein' (5,501) and 'Protein' (6,464):
  one kind appears as two. Carried as stated and recorded, not normalised.

RECENTLY REJECTED, with reasons (do not re-check): macdb (only 1,275 of 38,565 rows state an EFO id,
~940 terms, and junk such as '35.9'); metanetx chem_xref (3.4M rows keyed on MNX ids the graph does
not hold - islands, not links); uniprot_pdb (entry-level PDB keys vs the graph's chain-level ones);
unichem (shipped pair src1<->src22 useless here); pmidb (E. coli).

NEXT CANDIDATES (all materially different work, not template copies):
- DIRECTING THE DIFFERENTIAL: tally the export's `sources` column over the uncovered pairs. After
  B-106 the enzyme-substrate SYMBOL reading is 72.9% and its remaining gap is mostly PhosphoSite and
  SIGNOR/MIMP rows the graph's mimp/kea readings only partly cover, plus ProtMapper rows whose gene
  names the resource leaves empty. The INTERACTION symbol reading (32.2% / 67.5% expanded) is still
  dominated by SIGNOR's complexes (F-43) and by partly-read ligand-receptor resources
  (CellChatDB, CellPhoneDB), not by unread directories.
- A LESSON now recorded twice: before concluding a source is exhausted, check whether it states the
  same claim in a SECOND key system (protmapper: accession AND symbol). A second binding from the
  same rows is cheap and can move a different reading.
- The wide chemistry matrices (refmet already read; swisslipids, lipidmaps remain) and other OBO
  vocabularies (go is now readable with the same decoder, but sources/go would COLLIDE with the
  go_ontology asset's term keys - check before reading).
- cpad (4,710 rows: Regulator/Regulator_Type/Pathway/KEGG_ID/Regulation_Type/Outcome; needs a home,
  since the graph has no pathway-modulation edge).
- An aggregator (domino) rarely adds pairs; prefer a PRIMARY source. An annotated source (cgc) does
  not move the differential: it adds nodes a consumer reads, not molecule pairs.
- The enzsub SYMBOL reading is now 80.3% / 80.4%. Its remaining gap is PHOSPHOSITE and the MIMP rows
  whose file states no kinase (F-50): deepening MIMP is NOT tractable from the shipped tab, and
  PhosphoSite is a ProteomeScout-derived source, not a catalogue directory. So the enzsub symbol axis
  is near its ceiling for the sources available.
- The remaining unread catalogue sources (229 source relations; 6 DIRECTORIES still listed unread: 3 exact duplicates (tfcensus, psimi, wikipw) + 2 supersets whose extra files are non-human/unread (cellchat, rampdb) + 7 genuinely unread (cpad, elm_depr, goslim_gen, macdb[READ], metatlas, pfam_up, uniprot_basic)): a directory under sources/ that no asset
  under graph/project/asset/ names in its locator is unread. NOTE the source-relation count and the
  directory count differ: some sources have more than one source relation (acsn has two).
- Many remaining files are heavyweight (compartments 345MB, hmdb 953MB, locate 668MB XML in a zip) or
  legacy .xls (macrophage, matrisome, kinome, havugimana, kirouac2010, mirecords; slc was .xlsx and is
  now read). The general decoders added recently (obo zip-member, line_code, xlsx named sheet) are
  reusable; a legacy-XLS reader would unlock several .xls sources at once.

