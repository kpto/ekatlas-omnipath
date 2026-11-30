"""Molecule -[:IDENTIFIED_AS]-> Molecule, from a cross-reference."""

from ekatlas import (
    Claim,
    Edge,
    EdgeLabel,
    EdgeOptions,
    Limitation,
    Meaning,
    Purpose,
)

from project.graph.molecule.node import MoleculeNode


class IdentifiedAsEdge(Edge[MoleculeNode, MoleculeNode]):

    options = EdgeOptions(
        name="identified_as",
        annotations=(EdgeLabel("IDENTIFIED_AS"),),
        meaning=Meaning(
            purpose=Purpose(
                "Read which molecule keys denote one molecule: follow the edge from a "
                "molecule key to the canonical key it resolves to, so two accessions "
                "of one molecule can be treated as one.",
                limitations=(
                    Limitation(
                        "The edge states the authority's cross-reference, not a "
                        "biological claim; a molecule the authority does not "
                        "cross-reference has no edge and stays its own key."
                    ),
                    Limitation(
                        "Binding this edge publishes a molecule for every key the "
                        "authority names, most of which carry only their identity; a "
                        "consumer must read the edge before treating a molecule as "
                        "carrying prior knowledge."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "The edge runs from a molecule key to the canonical key the "
                    "authority cross-references it to."
                ),
            ),
        ),
    )
