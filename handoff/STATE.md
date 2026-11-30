HANDOFF STATE (after B-70)

Repo /home/paul/Repos/ekatlas-omnipath — git, latest commit 821811a, tree clean.
Build: cd graph && uv run ekatlas run --project project (~2.5 min) -> build/graph.jsonl + workflow_plan.json.
Gates: uv run --directory graph pyright (0); pytest -q (10 passed, ~3 min); ekatlas check --project project.
Framework: ~/Repos/ekatlas at 34e2779b; after a framework change run: cd graph && uv sync --reinstall-package ekatlas.
Export: ekatlas export --project project --console --snapshot .../graph/build/workflow_plan.json --force --output .../graph/exports/site.

CURRENT BUILD: 6,779,194 nodes / 5,003,206 edges; 0 duplicate keys, 0 orphan edges.
ekatlas check: Nodes (7), Edges (15), Source relations (65), Derived relations (155), Bindings (61).
Predicates 15; record kinds 7. Consensus 2,061,328 pairs (unchanged by B-70).

B-70 (last turn): RaMP metabolite identifiers.
- Census finding: identifiers are in chem_props.chem_source_id ("hmdb:HMDB0000001", "chebi:10041"), NOT in analytesynonym (that table holds names; its source column names the supplying resource, not the system).
- modules/sqlite_query.py: member now optional (gzipped database container, decompressed to cache).
- asset/ramp.py + relation/source/ramp/identifiers.py + RampIdentifierToChemicalRows identity stage.
- identity edges 427,499 -> 669,364; 241,865 RAMP links; 210,696 RAMP keys; HMDB molecule keys 332 -> 217,776 (merging with metachatdb/mebocost keys); CHEBI keys unchanged (24,089 from MatrixDB).
- Ledger: proposal P-69, revision B-70, evaluation recorded.

DECODERS: headered-text (zip/tar members, globs, positional, strict_mode/null_padding/all_varchar/compression/quote/escape/where/qualify), mitab, xlsx (sheet option), obo (where option), rdata, xml_attributes (element/attributes/children/member), sqlite_query (member optional, query, cache /tmp/ekatlas-sqlite keyed by path+size+mtime).

DIFFERENTIAL: graph/scripts/differential.py OLD NEW (compares by record key: per-type counts, removed/added).
- B-60 recorded cross-revision: 4eb0c81 (3,262,062 nodes) vs then-HEAD: shared 3,262,062, removed 0, added 2,783,359; every layer untouched by later revisions reported identical counts.
- The B-34 worktree /tmp/opencode/ekatlas-b34 was DELETED to free /tmp. Regenerate: git worktree add /tmp/opencode/ekatlas-b34 4eb0c81; ln -s <repo>/sources /tmp/opencode/ekatlas-b34/sources; cd graph && uv sync && uv run ekatlas run.
- Resource-level differential vs OmniPath: ABSENT — no export in workspace. Needs user: place export under /tmp/opencode or sources/, then uv run python graph/scripts/differential.py <export> graph/build/graph.jsonl.

BREADTH: 65 of 199 sources; 134 unread. Cheap delimited tables exhausted. Remaining need decoders (R nested lists: cellchat/inweb/italk; nested XML beyond one level; 8 GB pfam_up dump) or are duplicate releases (collectri2, cellphonedb vs cellphonedb_git, connectomedb2020/2025, dorothea/dorothea_git).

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

LEDGER: 70 revisions, 27 findings, ~58 evaluations, in graph/project/journal/events.
