"""Molecule -[:CONTAINS]-> Molecule, from a curated complex membership row."""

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


class ContainsEdge(Edge[MoleculeNode, MoleculeNode]):

    options = EdgeOptions(
        name="contains",
        annotations=(EdgeLabel("CONTAINS"),),
        meaning=Meaning(
            purpose=Purpose(
                "Read the membership a source lists: follow the edge from a complex "
                "to each molecule it contains.",
                limitations=(
                    Limitation(
                        "The source states a list with no order or count, so the edge "
                        "asserts membership and not stoichiometry or assembly order."
                    ),
                ),
            ),
            claims=(
                Claim("The edge runs from the complex to the subunit it lists."),
            ),
        ),
    )

    complex_name: PropertySlot[str | None] = property(
        meaning=Meaning(
            claims=(Claim("The name the source states for the complex."),),
        ),
    )

    reference: PropertySlot[str | None] = property(
        meaning=Meaning(
            claims=(
                Claim("The reference the source states for the complex."),
            ),
        ),
    )
