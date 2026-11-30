"""Molecule -[:ACTS_ON]-> Molecule, from a curated causal action."""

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


class ActsOnEdge(Edge[MoleculeNode, MoleculeNode]):

    options = EdgeOptions(
        name="acts_on",
        annotations=(EdgeLabel("ACTS_ON"),),
        meaning=Meaning(
            purpose=Purpose(
                "Read the causal action a source asserts one molecule has on "
                "another, so a consumer can follow what acts on a molecule and by "
                "which effect and mechanism.",
                limitations=(
                    Limitation(
                        "An action is a curator's reading of one publication, not a "
                        "measurement, and the graph has not verified the mechanism."
                    ),
                    Limitation(
                        "The cell and tissue the curators recorded describe the "
                        "experiment, not a condition the action holds in."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "The edge runs from the acting molecule to the molecule acted on."
                ),
            ),
        ),
    )

    effect: PropertySlot[str | None] = property(
        meaning=Meaning(
            claims=(Claim("The effect the source states for the action."),),
        ),
    )

    mechanism: PropertySlot[str | None] = property(
        meaning=Meaning(
            claims=(Claim("The mechanism the source states for the action."),),
        ),
    )

    residue: PropertySlot[str | None] = property(
        meaning=Meaning(
            claims=(
                Claim(
                    "The residue the source states when the mechanism modifies one."
                ),
            ),
        ),
    )

    reference: PropertySlot[str | None] = property(
        meaning=Meaning(
            claims=(
                Claim(
                    "The literature identifier the source states for the action."
                ),
            ),
        ),
    )
