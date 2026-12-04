"""OntologyTerm -[:RENAMED_TO]-> OntologyTerm, from a vocabulary rename."""

from ekatlas import (
    Claim,
    Edge,
    EdgeLabel,
    EdgeOptions,
    Limitation,
    Meaning,
    Purpose,
)

from project.graph.ontology.node import OntologyTermNode


class RenamedToEdge(Edge[OntologyTermNode, OntologyTermNode]):

    options = EdgeOptions(
        name="renamed_to",
        annotations=(EdgeLabel("RENAMED_TO"),),
        meaning=Meaning(
            purpose=Purpose(
                "Read which identifier a vocabulary has superseded: follow the edge "
                "from an identifier the vocabulary no longer defines to the one it "
                "now uses, so a consumer holding an old identifier reaches its term.",
                limitations=(
                    Limitation(
                        "The edge states the vocabulary's rename and nothing about the "
                        "term's meaning; a superseded identifier the vocabulary renames "
                        "to something it does not define has no edge."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "The edge runs from a superseded identifier to the identifier the "
                    "vocabulary now uses."
                ),
            ),
        ),
    )
