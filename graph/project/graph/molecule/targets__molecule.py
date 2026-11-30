"""Molecule -[:TARGETS]-> Molecule, from a reported drug-gene interaction."""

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


class TargetsEdge(Edge[MoleculeNode, MoleculeNode]):

    options = EdgeOptions(
        name="targets",
        annotations=(EdgeLabel("TARGETS"),),
        meaning=Meaning(
            purpose=Purpose(
                "Read the interaction a source reports between a small molecule and "
                "another molecule, so a consumer can follow what a drug is reported "
                "to act on and in what reported way.",
                limitations=(
                    Limitation(
                        "A reported interaction is an asserting database's claim, not "
                        "a measured potency, a therapeutic effect or an approved "
                        "indication."
                    ),
                    Limitation(
                        "The action is the asserting database's own vocabulary, so two "
                        "databases' words for one action stay distinct."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "The edge runs from the small molecule to the molecule the "
                    "database reports it interacting with."
                ),
            ),
        ),
    )

    action: PropertySlot[str | None] = property(
        meaning=Meaning(
            claims=(
                Claim(
                    "The action the asserting database reports, in its own vocabulary."
                ),
            ),
        ),
    )

    score: PropertySlot[float | None] = property(
        meaning=Meaning(
            claims=(
                Claim(
                    "The score the asserting database reports; it is that database's "
                    "own and is not comparable with another's."
                ),
            ),
        ),
    )

    asserted_by: PropertySlot[str | None] = property(
        meaning=Meaning(
            claims=(
                Claim("The database the merged resource attributes the row to."),
            ),
        ),
    )
