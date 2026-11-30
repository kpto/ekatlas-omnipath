"""Molecule -[:PARTICIPATES_IN]-> Pathway, from a curated membership row."""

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
from project.graph.pathway.node import PathwayNode


class ParticipatesInEdge(Edge[MoleculeNode, PathwayNode]):

    options = EdgeOptions(
        name="participates_in",
        annotations=(EdgeLabel("PARTICIPATES_IN"),),
        meaning=Meaning(
            purpose=Purpose(
                "Read the membership a source states: follow the edge from a molecule "
                "to each pathway the source places it in.",
                limitations=(
                    Limitation(
                        "The edge states the source's placement of a molecule in a "
                        "grouping; it carries no role, no order and no direction "
                        "inside the pathway."
                    ),
                ),
            ),
            claims=(
                Claim("The edge runs from the molecule to the pathway that lists it."),
            ),
        ),
    )
