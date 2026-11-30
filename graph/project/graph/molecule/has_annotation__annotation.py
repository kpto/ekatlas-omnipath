"""Molecule -[:HAS_ANNOTATION]-> Annotation, from a curated association row."""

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

from project.graph.annotation.node import AnnotationNode
from project.graph.molecule.node import MoleculeNode


class HasAnnotationEdge(Edge[MoleculeNode, AnnotationNode]):

    options = EdgeOptions(
        name="has_annotation",
        annotations=(EdgeLabel("HAS_ANNOTATION"),),
        meaning=Meaning(
            purpose=Purpose(
                "Read what a source asserts about a molecule: follow the edge from the "
                "molecule to each annotation it carries.",
                limitations=(
                    Limitation(
                        "An association edge is a source's assertion, not a "
                        "mechanism, a diagnosis or a statement about a patient."
                    ),
                ),
            ),
            claims=(
                Claim("The edge runs from the molecule to the annotation about it."),
            ),
        ),
    )

    score: PropertySlot[float | None] = property(
        meaning=Meaning(
            claims=(
                Claim(
                    "The score the source states for the association; it is the "
                    "source's own and not comparable across sources."
                ),
            ),
        ),
    )
