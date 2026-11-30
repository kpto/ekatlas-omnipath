"""Molecule -[:LIGAND_RECEPTOR]-> Molecule, from a curated ligand-receptor pair."""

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


class LigandReceptorEdge(Edge[MoleculeNode, MoleculeNode]):

    options = EdgeOptions(
        name="ligand_receptor",
        annotations=(EdgeLabel("LIGAND_RECEPTOR"),),
        meaning=Meaning(
            purpose=Purpose(
                "Read the ligand-receptor pair a source records, so a consumer can "
                "follow which ligand a receptor is paired with and where the source "
                "places the ligand.",
                limitations=(
                    Limitation(
                        "A pair is the source's own pairing: it states no cell type, "
                        "no tissue and no effect, and it is not evidence that the pair "
                        "signals in any particular setting."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "The edge runs from the ligand to the receptor the source records "
                    "with it."
                ),
            ),
        ),
    )

    ligand_location: PropertySlot[str | None] = property(
        meaning=Meaning(
            claims=(
                Claim(
                    "The location the source records for the ligand; a ligand the "
                    "source records in more than one location carries them joined, and "
                    "a source that records none carries the value unstated."
                ),
            ),
        ),
    )

    asserted_by: PropertySlot[str | None] = property(
        meaning=Meaning(
            claims=(Claim("The resource that records the pair."),),
        ),
    )
