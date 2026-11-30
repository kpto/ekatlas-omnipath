"""Molecule -[:MODIFIES]-> Molecule, from a curated enzyme-substrate row."""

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


class ModifiesEdge(Edge[MoleculeNode, MoleculeNode]):

    options = EdgeOptions(
        name="modifies",
        annotations=(EdgeLabel("MODIFIES"),),
        meaning=Meaning(
            purpose=Purpose(
                "Read the modification a source asserts an enzyme makes to a "
                "molecule, so a consumer can follow which enzymes act on a molecule "
                "and at which residue.",
                limitations=(
                    Limitation(
                        "A modification is a curated pair, not an observation in any "
                        "cell, and the source states no reference for it."
                    ),
                    Limitation(
                        "The residue is stated for the organism the source gives, so "
                        "a rodent residue is not the human one."
                    ),
                ),
            ),
            claims=(
                Claim("The edge runs from the enzyme to the modified molecule."),
            ),
        ),
    )

    residue: PropertySlot[str | None] = property(
        meaning=Meaning(
            claims=(
                Claim("The modified residue the source states for the substrate."),
            ),
        ),
    )

    organism: PropertySlot[str | None] = property(
        meaning=Meaning(
            claims=(
                Claim(
                    "The organism the source states for the substrate the residue "
                    "belongs to."
                ),
            ),
        ),
    )

    asserted_by: PropertySlot[str | None] = property(
        meaning=Meaning(
            claims=(Claim("The resource that states the modification."),),
        ),
    )
