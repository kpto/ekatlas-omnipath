"""Molecule -[:POST_TRANSCRIPTIONALLY_REGULATES]-> Molecule, from a pair."""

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


class PostTranscriptionallyRegulatesEdge(Edge[MoleculeNode, MoleculeNode]):

    options = EdgeOptions(
        name="post_transcriptionally_regulates",
        annotations=(EdgeLabel("POST_TRANSCRIPTIONALLY_REGULATES"),),
        meaning=Meaning(
            purpose=Purpose(
                "Read the post-transcriptional regulation a source reports between a "
                "microRNA and a target, so a consumer can follow what acts on a gene's "
                "expression after transcription and in which reported direction.",
                limitations=(
                    Limitation(
                        "The pair is a curated reading of one publication; the graph "
                        "states no binding site, no transcript and no cell type, and "
                        "the effect is the source's own word."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "The edge runs from the microRNA to the molecule it is reported to "
                    "act on."
                ),
            ),
        ),
    )

    effect: PropertySlot[str | None] = property(
        meaning=Meaning(
            claims=(
                Claim(
                    "The effect the source reports for the pair, in the source's own "
                    "vocabulary."
                ),
            ),
        ),
    )

    reference: PropertySlot[str | None] = property(
        meaning=Meaning(
            claims=(
                Claim("The publication identifier the source records for the pair."),
            ),
        ),
    )
