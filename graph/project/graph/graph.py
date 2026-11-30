"""The one graph declaration for the signalling prior-knowledge graph.

The declaration carries the project's root meaning: one expected use, the
limitations of that use and the claims that hold across the release.
"""

from ekatlas import Claim, Graph, GraphOptions, Limitation, Meaning, Purpose


class SignallingGraph(Graph):

    options = GraphOptions(
        name="signalling",
        meaning=Meaning(
            purpose=Purpose(
                "Signalling prior-knowledge review: for a molecule, gene product or "
                "complex a signalling or omics analyst names, read the prior "
                "knowledge assembled about it - which other molecules it interacts "
                "with or modifies, which complexes and pathways contain it, how it is "
                "annotated, and the intercellular roles it plays - with, for every "
                "assertion, the resources that support it and, where the source gives "
                "one, the reference, the graph's own consensus over those resources, "
                "and a flag for what the graph inferred rather than read.",
                limitations=(
                    Limitation(
                        "Not tissue-, cell-type- or condition-specific: the sources "
                        "carry no such context, so a relation is not evidence about any "
                        "particular cell or state."
                    ),
                    Limitation(
                        "Prior knowledge about molecules, not a measurement, a mechanism "
                        "or a causal claim: a relation is asserted, not observed, and "
                        "co-assertion is not causation."
                    ),
                    Limitation(
                        "Sources conflict and the graph keeps the conflict: "
                        "contradictory assertions are retained with their sources "
                        "rather than resolved into one row."
                    ),
                    Limitation(
                        "A confidence measure (curation effort, reference count, "
                        "consensus) states how well attested an assertion is, not how "
                        "biologically significant it is."
                    ),
                    Limitation(
                        "A missing direction or effect sign is unknown, not evidence of "
                        "no effect; an absent relation means the sources in scope do "
                        "not assert it, not that no such relation holds."
                    ),
                    Limitation(
                        "Coverage is bounded by the source data in scope: a resource "
                        "that is absent, or a snapshot taken at another time, is a "
                        "stated gap - the graph neither invents a relation nor claims "
                        "completeness for what it did not read."
                    ),
                    Limitation(
                        "Rodent relations are homology-translated from human and "
                        "thinner; a rodent relation is not an independent observation."
                    ),
                    Limitation(
                        "Some content is inferred by this graph rather than read from a "
                        "source (enzyme-PTM effect signs; complex annotations inherited "
                        "from members) and is flagged as inferred."
                    ),
                    Limitation(
                        "Not a quantitative model, a pathway simulator or a "
                        "drug-efficacy statement."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "In scope is the signalling knowledge that relates molecules: "
                    "physical, functional, transcriptional, post-transcriptional, "
                    "ligand-receptor and small-molecule interactions; enzyme-PTM "
                    "relationships; protein complexes and their membership; molecular "
                    "and complex annotations; and intercellular roles - for human, "
                    "mouse and rat."
                ),
                Claim(
                    "Each source relation is the rows its source states, at the "
                    "source's grain, identity and absence."
                ),
                Claim(
                    "Identity is the source accession (UniProt AC, HGNC symbol, complex "
                    "resource id, ontology term); a label is display only."
                ),
                Claim(
                    "Every asserted relation states the resource or resources that "
                    "support it, and where the source gives one the reference."
                ),
                Claim(
                    "One relation is one assertion by the source that states it, and "
                    "names that source."
                ),
                Claim(
                    "Every derived relation names the computation and the inputs that "
                    "produced it, so each value in the graph traces to a source "
                    "statement or to a declared step."
                ),
                Claim(
                    "Direction and effect are stated per relation, with unknown allowed."
                ),
            ),
        ),
    )
