# Start here: the design record

Answer these before writing a declaration, and **keep the answers**. This file
is the model a cold reader reads before the code: the directory briefs and the
declarations assume it. The project starts with placeholder answers, and
`uv run pytest` fails until this file and the graph declaration are answered.

## 1. Why does this graph exist?

- What decision or question should it support?
- For whom?
- What is it explicitly not for?

> **Decision:** whether a molecular relation an analyst is about to cite is
> asserted by prior knowledge, by which resources, on what basis, and whether the
> graph read it or inferred it. **For whom:** a signalling or omics analyst
> interpreting a molecule or molecule set, and the tools and analyses that
> consume the graph. **Not for:** evidence about a particular cell type,
> tissue or condition; a measurement, a mechanism or a causal claim; a
> quantitative model, a pathway simulator or a drug-efficacy statement. The full
> argument is the root `Meaning` in `project/graph/graph.py`.

## 2. What exists?

- Which record kinds does the graph assert?
- For each record, what does one record mean?
- What identifies it, and what may a consumer not infer from it?
- Which reference tables or controlled vocabularies are records, and which are
  values? If a consumer needs a name, category or threshold, where does it live?
- If a site and a station, or two similar kinds, share a use, is that a category,
  a template, or two unrelated records? State why.

> **Asserted today**
>
> - **Molecule** (node): one molecule a source names and prior knowledge is
>   asserted about. Identity: the accession the source states, with the
>   accession system it belongs to. A consumer must not infer that the molecule
>   is present, active, modified or relevant in any cell, tissue or condition;
>   it is a name under which assertions are collected. A row that states no
>   identifier supplies no molecule.
> - **Annotation** (node): one thing a source asserts about a molecule — the
>   kind of assertion, what the source states and the curation it came from. A
>   consumer must not read it as a measured property, a mechanism or a clinical
>   statement.
> - **Pathway** (node): one pathway a source states, keyed by the name the source
>   gives because it states no identifier. A consumer must not read it as a
>   reaction scheme, an ordering or a mechanism.
> - **InteractionConsensus** (node): one unordered pair of genes and how many
>   distinct sources assert that they interact. The count is support, not
>   confidence: two sources that re-export one curation count as two.
> - **IntercellularRole** (node): one part a molecule plays across cells, carrying
>   the category the source flags and the graph's reading of whether that flag is
>   locational or functional.
> - **Regulates** (edge, molecule to molecule): one transcriptional regulation a
>   source asserts, carrying the source's own sign, weight and set list.
> - **ActsOn** (edge, molecule to molecule): one curated causal action, carrying
>   the effect, mechanism and residue the source states and its reference.
> - **Modifies** (edge, molecule to molecule): one enzyme-substrate modification,
>   carrying the residue and the organism the source gives.
> - **Targets** (edge, molecule to molecule): one reported small-molecule to
>   molecule interaction, carrying the reported action, the score and the database
>   that asserts it.
> - **PostTranscriptionallyRegulates** (edge, molecule to molecule): one reported
>   microRNA to target interaction, carrying the reported effect and the reference.
> - **IdentifiedAs** (edge, molecule to molecule): the cross-reference from a
>   molecule key to the canonical key it resolves to. Binding it publishes a
>   molecule for every key the authority names, most carrying only their identity.
> - **InteractsWith** (edge, molecule to molecule): one binary physical interaction,
>   carrying the experimental system, the kind of experiment, the throughput and
>   the reference. It is symmetric and unsigned.
> - **LigandReceptor** (edge, molecule to molecule): one ligand-receptor pair,
>   carrying the location the source records for the ligand.
> - **Contains** (edge, molecule to molecule): one complex membership the source
>   lists, carrying the complex's name and reference.
> - **HasAnnotation** (edge, molecule to annotation): the link from a molecule to
>   one assertion about it, carrying the source's own score.
> - **ParticipatesIn** (edge, molecule to pathway): the link from a molecule to a
>   pathway a source places it in.
> - **HasRole** (edge, molecule to intercellular role): the link from a molecule to
>   a part it plays across cells.
>
> **Required next, under the same purpose**
>
> Every layer the scope names now has a declared relation, and the identity
> relation resolves two of the graph's accession systems onto a canonical key.
> What remains is breadth and the semantics the kind list does not cover: more
> sources for each layer, restricting the identity links to the keys the graph
> already names, the consensus over several sources that assert one relation, the
> flag for content the graph infers rather than reads, and a row-level comparison
> against another build's export.
>
> **Reference tables and controlled vocabularies.** The **accession system**
> (UniProt, HGNC, miRBase, ChEBI, a complex resource) is a value a consumer must
> interpret; today it is a claimed string on the molecule and must become a
> record so a consumer reads the system's name and scope, not a bare code. The
> **effect sign** (stimulation, inhibition, unknown) and the **interaction kind**
> (physical, functional, transcriptional, post-transcriptional, ligand-receptor,
> small-molecule, enzyme-substrate) are the same case: each is a stated value
> vocabulary or a record with a name and a direction, never an unexplained
> string.
>
> **Category or separate records.** The molecule kinds share one use — a
> consumer reads prior knowledge about whatever molecule it names — so they are
> one concrete record with the accession system as a stated value, not five
> records. A category is not used because no consumer asks about the kinds
> through a kind-specific meaning; the kind is an attribute of the identity, not
> a separate use. Two records that share a name but not a use are kept apart.

## 3. What supplies them?

- Which domain relations does the graph read?
- For each relation: what is one row, what identifies it, and what does it not
  guarantee?
- Which relation is reused by several records?
- Which computation is private and should be a stage rather than a relation?
- Which source format needs an adapter, and what schema, null assumptions, grain
  and identity must that adapter preserve without transforming?
- Which value calculation is missing from the shipped operation set, and what
  are its argument and result types?
- Which calculation changes the row count or grain, and therefore needs a
  relation operation and a matching `Definition` grain?
- For each threshold or comparison, which direction is adverse: a minimum or a
  maximum? The number alone does not say.
- What makes a row a valid measurement? If a row carries a blank value, is it a
  reading, an analysed sample, or neither? Which count would a reader expect?
- Which source is semi-structured or irregular, and which nested or optional
  fields must be preserved rather than flattened or inferred?

> - **Relations read.** One source relation per resource file, typed to that
>   file's own columns and grain, and derived relations for the graph's own
>   computations. Each `Contract` states one row's grain and identity in the
>   source's own key fields.
> - **Reuse.** The molecule rows feed the molecule record and both endpoints of
>   the regulation edge; the regulation rows feed the edge.
> - **Private computation.** Projecting a regulation onto each of its two
>   molecules and collapsing them to one row per molecule is mechanics: it is
>   staged privately and published once as `regulation_molecules`, so the plan
>   shows it without inventing a purpose per operator.
> - **Adapters built.** The framework reads csv, json and parquet. A
>   project-local headered-text adapter (`modules/headered_text.py`) reads a
>   delimited file whose header is not a lowercase identifier, a file whose
>   header follows metadata lines, and a member inside a zip; it renames each
>   column to the declared name and changes no value. Sources still to adapt:
>   R data (`.rda`, `.rds`), spreadsheets (`.xls`, `.xlsx`), ontologies
>   (`.obo`), GMT and PSI-MITAB.
> - **Value operations missing.** Splitting a delimited list into an array was
>   not shipped; it is a project-local `split_text` operation in `expression/`
>   with its emitter in `modules/`, composed in `manifest.py`. Mapping a
>   source's own sign or effect vocabulary onto the graph's vocabulary is the
>   next one.
> - **Grain changes.** Collapsing molecules to one row per accession, and
>   reconciling several sources' assertions of one regulation into one stated
>   consensus, change the grain; they are relation operations or derived
>   relations with a matching `Definition` grain.
> - **Adverse direction.** A confidence weight is adverse at a maximum (a high
>   weight is strong support); a curation effort is adverse at a minimum. The
>   number alone does not say, so the direction is stated where it is compared.
> - **A valid row.** A row is a source's assertion, never a measurement. A row
>   that states no molecule identifier asserts nothing and is dropped, not
>   defaulted; a row whose sign is blank asserts a regulation of unknown sign,
>   not the absence of a regulation.
> - **Irregular sources.** The nested and optional fields (a list of asserting
>   sets, a list of references, an optional residue, an optional stoichiometry)
>   are preserved as the source states them rather than flattened or inferred by
>   a decoder; a declared list is split by a stated operation, not by an
>   adapter.

## 4. How does each relation fulfil each record?

For each binding:

- Which record use does the relation answer?
- At what grain and identity?
- What coverage does the relation actually supply?
- Where does it fall short?
- What can a cold reader verify from the graph alone: which result or reading
  supports each conclusion, and where is that path?

> - **Molecule** is fulfilled by `regulation_molecules`. One row per molecule the
>   regulations name, keyed by the gene symbol. Coverage: every molecule the
>   source names on either side of a regulation, once each. Shortfall: the source
>   states symbols, not accessions, so the symbol is the key, and a rename or a
>   symbol shared by two genes is one node; a row with no symbol supplies none.
> - **Regulates** is fulfilled by `targets`. One row per regulation, keyed by the
>   ordered pair. Coverage: every regulation the source states. Shortfall: the
>   edge carries the source's own weight and set list; a pair the source repeats
>   supplies one edge.
>
> A cold reader verifies each conclusion from the published graph alone: the
> molecule node carries the symbol the source wrote and the accession system, and
> the edge names its two endpoints by the same keys, so every edge resolves to
> two published molecules.

## 5. What is the first slice?

The first slice is the smallest set of record and relation kinds that makes one
real question explainable end to end; it is not a fixed count. Write the graph
declaration and its meanings first, then the one relation and binding that
answer the question. Run `uv run pytest` and `uv run pyright`. A project with no
derived relation, stage, adapter or operation is valid when the domain does not
need one.

> The first slice is the **Molecule** record and the **Regulates** edge over one
> transcriptional regulation source, built end to end: `ekatlas check` reads the
> argument back, `pytest` passes, and `ekatlas run` publishes molecules and
> regulations to `build/graph.jsonl`. It is built, and twelve slices now stand on
> it: transcriptional regulations, curated causal actions, binary physical
> interactions, ligand-receptor pairing, enzyme-substrate modifications, complex
> membership, molecule annotations, pathway membership, intercellular roles,
> small-molecule targeting and post-transcriptional regulation, over twelve
> source relations and eighteen accession systems, with one `molecules` relation
> that publishes every molecule once. Every layer the scope names now has a
> declared relation. What remains under the same purpose is breadth, not new
> layers: more sources for each layer, an identity step that resolves one
> molecule across accession systems, the consensus over several sources that
> assert one relation and the flag for content the graph infers rather than
> reads, and the sign and effect vocabularies as stated values rather than source
> strings.
