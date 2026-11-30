"""Molecule -[:INTERACTS_WITH]-> Molecule, from a binary physical interaction."""

from ekatlas import (
    Claim,
    Edge,
    EdgeLabel,
    EdgeOptions,
    Limitation,
    Meaning,
    PropertySlot,
    Purpose,
    property,
)

from project.graph.molecule.node import MoleculeNode


class InteractsWithEdge(Edge[MoleculeNode, MoleculeNode]):

    options = EdgeOptions(
        name="interacts_with",
        annotations=(EdgeLabel("INTERACTS_WITH"),),
        meaning=Meaning(
            purpose=Purpose(
                "Read the physical binding a source asserts between two molecules, so "
                "a consumer can follow what a molecule binds and by which experiment "
                "it was shown.",
                limitations=(
                    Limitation(
                        "A physical interaction is symmetric and unsigned: the edge "
                        "states that the source records the pair, not which molecule "
                        "acts on which, and not whether either is affected."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "The edge runs between two molecules the source records as "
                    "physically interacting."
                ),
            ),
        ),
    )

    detection_method: PropertySlot[str | None] = property(
        meaning=Meaning(
            claims=(
                Claim("The experimental system the source records for the pair."),
            ),
        ),
    )

    detection_method_term: PropertySlot[str | None] = property(
        meaning=Meaning(
            claims=(
                Claim(
                    "The vocabulary identifier the source states for the detection "
                    "method, which denotes the ontology_term record keyed OBO: plus "
                    "that identifier; a source that states none carries unstated."
                ),
            ),
        ),
    )

    interaction_kind: PropertySlot[str | None] = property(
        meaning=Meaning(
            claims=(
                Claim(
                    "The kind of experiment the source records: a physical or a "
                    "genetic interaction, or the exchange format's interaction type."
                ),
            ),
        ),
    )

    asserted_by: PropertySlot[str | None] = property(
        meaning=Meaning(
            claims=(
                Claim(
                    "The database the asserting source attributes the interaction to."
                ),
            ),
        ),
    )

    interaction_type_term: PropertySlot[str | None] = property(
        meaning=Meaning(
            claims=(
                Claim(
                    "The vocabulary identifier the source states for the interaction "
                    "type, which denotes the ontology_term record keyed OBO: plus that "
                    "identifier; a source that states none carries unstated."
                ),
            ),
        ),
    )

    reference: PropertySlot[str | None] = property(
        meaning=Meaning(
            claims=(
                Claim("The publication identifier the source records for the row."),
            ),
        ),
    )
