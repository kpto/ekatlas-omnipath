"""Molecule -[:HAS_STRUCTURE]-> Structure, from a structure-chain mapping."""

from ekatlas import Claim, Edge, EdgeLabel, EdgeOptions, Limitation, Meaning, Purpose

from project.graph.molecule.node import MoleculeNode
from project.graph.structure.node import StructureNode


class HasStructureEdge(Edge[MoleculeNode, StructureNode]):

    options = EdgeOptions(
        name="has_structure",
        annotations=(EdgeLabel("HAS_STRUCTURE"),),
        meaning=Meaning(
            purpose=Purpose(
                "Read the structures a molecule was observed in: follow the edge from the molecule to each structure chain that maps to it.",
                limitations=(
                    Limitation(
                        "The edge states that an entry's chain maps to the molecule's accession, not that the molecule's interaction or state is established."
                    ),
                ),
            ),
            claims=(Claim("The edge runs from the molecule to a structure chain that maps to it."),),
        ),
    )
