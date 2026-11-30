"""Molecule -[:DRUG_INTERACTS_WITH]-> Molecule, from a drug interaction row."""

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


class DrugInteractsWithEdge(Edge[MoleculeNode, MoleculeNode]):

    options = EdgeOptions(
        name="drug_interacts_with",
        annotations=(EdgeLabel("DRUG_INTERACTS_WITH"),),
        meaning=Meaning(
            purpose=Purpose(
                "Read which drugs a source records as interacting with each other: "
                "follow the edge from one drug to the other.",
                limitations=(
                    Limitation(
                        "A drug interaction is a statement about giving two drugs "
                        "together, not a physical interaction between molecules and not "
                        "an observation in a patient."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "The edge runs between two drugs a source records as interacting."
                ),
            ),
        ),
    )

    severity: PropertySlot[str | None] = property(
        meaning=Meaning(
            claims=(Claim("The severity the source states for the pair."),),
        ),
    )

    asserted_by: PropertySlot[str | None] = property(
        meaning=Meaning(
            claims=(Claim("The resource that records the interaction."),),
        ),
    )
