"""Molecule -[:REGULATES]-> Molecule, from a regulation row."""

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


class RegulatesEdge(Edge[MoleculeNode, MoleculeNode]):

    options = EdgeOptions(
        name="regulates",
        annotations=(EdgeLabel("REGULATES"),),
        meaning=Meaning(
            purpose=Purpose(
                "Read what a source asserts acts on a molecule: follow the edge from "
                "the regulating molecule to the molecule it regulates.",
                limitations=(
                    Limitation(
                        "A regulation is a source's assertion, not a measurement or a "
                        "mechanism, and it carries no cell, tissue or condition."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "The edge runs from the regulating molecule to the regulated "
                    "molecule."
                ),
            ),
        ),
    )

    weight: PropertySlot[float | None] = property(
        meaning=Meaning(
            claims=(Claim("The source's own confidence weight for the pair."),),
        ),
    )

    sign: PropertySlot[str | None] = property(
        meaning=Meaning(
            claims=(Claim("The sign the merged source states for the pair."),),
        ),
    )

    asserted_by: PropertySlot[str | None] = property(
        meaning=Meaning(
            claims=(
                Claim(
                    "The sets the merged source that asserts the pair, joined as the "
                    "source joins them."
                ),
            ),
        ),
    )
