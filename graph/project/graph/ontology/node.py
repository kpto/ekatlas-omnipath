"""The ontology term record: one term a vocabulary defines."""

from ekatlas import (
    Claim,
    Limitation,
    Meaning,
    Node,
    NodeLabel,
    NodeOptions,
    PropertySlot,
    Purpose,
    property,
)


class OntologyTermNode(Node):

    options = NodeOptions(
        name="ontology_term",
        annotations=(NodeLabel("OntologyTerm"),),
        meaning=Meaning(
            purpose=Purpose(
                "Name one term a vocabulary defines, so a consumer can read what the "
                "identifier a relation carries actually means.",
                limitations=(
                    Limitation(
                        "The record states the term's name and first parent, not its "
                        "definition, and not that any source used it."
                    ),
                ),
            ),
            claims=(
                Claim("The term is identified by the identifier the vocabulary states."),
            ),
        ),
    )

    name: PropertySlot[str | None] = property(
        meaning=Meaning(claims=(Claim("The term's name as the vocabulary states it."),)),
    )

    parent_id: PropertySlot[str | None] = property(
        meaning=Meaning(
            claims=(
                Claim("The first parent the vocabulary states for the term."),
            ),
        ),
    )

    generic_slim: PropertySlot[bool | None] = property(
        meaning=Meaning(
            claims=(
                Claim(
                    "Whether the generic GO slim selects the term; unstated for a term "
                    "the graph reads from another vocabulary."
                ),
            ),
        ),
    )
