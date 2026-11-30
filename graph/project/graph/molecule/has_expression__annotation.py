"""Molecule -[:HAS_EXPRESSION]-> Annotation, from an atlas expression row."""

from ekatlas import Claim, Edge, EdgeLabel, EdgeOptions, Limitation, Meaning, Purpose

from project.graph.annotation.node import AnnotationNode
from project.graph.molecule.node import MoleculeNode


class HasExpressionEdge(Edge[MoleculeNode, AnnotationNode]):

    options = EdgeOptions(
        name="has_expression",
        annotations=(EdgeLabel("HAS_EXPRESSION"),),
        meaning=Meaning(
            purpose=Purpose(
                "Read where a gene was recorded as expressed: follow the edge from the molecule to each tissue or cell type the atlas stained.",
                limitations=(
                    Limitation(
                        "The edge states that an antibody stained the tissue for the gene, not an abundance and not a claim about another cell or condition."
                    ),
                ),
            ),
            claims=(Claim("The edge runs from the molecule to an expression annotation about it."),),
        ),
    )
