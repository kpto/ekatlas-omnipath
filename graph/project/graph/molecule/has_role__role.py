"""Molecule -[:HAS_ROLE]-> IntercellularRole, from a role flag."""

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
from project.graph.role.node import IntercellularRoleNode


class HasRoleEdge(Edge[MoleculeNode, IntercellularRoleNode]):

    options = EdgeOptions(
        name="has_role",
        annotations=(EdgeLabel("HAS_ROLE"),),
        meaning=Meaning(
            purpose=Purpose(
                "Read the roles a source flags for a molecule: follow the edge from "
                "the molecule to each part it plays across cells.",
                limitations=(
                    Limitation(
                        "The edge states that the source flags the role; it is not "
                        "evidence that the molecule plays it in any particular cell or "
                        "tissue."
                    ),
                ),
            ),
            claims=(
                Claim("The edge runs from the molecule to a role flagged for it."),
            ),
        ),
    )
