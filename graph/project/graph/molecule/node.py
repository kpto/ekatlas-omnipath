"""The molecule record: the entity prior knowledge is asserted about."""

from ekatlas import (
    Claim,
    Limitation,
    Meaning,
    Node,
    NodeLabel,
    NodeOptions,
    PropertySlot,
    Purpose,
    property,
)


class MoleculeNode(Node):

    options = NodeOptions(
        name="molecule",
        annotations=(NodeLabel("Molecule"),),
        meaning=Meaning(
            purpose=Purpose(
                "Name the molecule a consumer reads prior knowledge about: the "
                "protein, gene product, complex, miRNA or small molecule the "
                "assertions in this graph are about.",
                limitations=(
                    Limitation(
                        "A molecule is the entity a source names, not a specimen, a "
                        "measurement or a state; nothing about a particular cell, "
                        "tissue or condition attaches to it."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "The molecule is identified by an accession in an accession system "
                    "a source states."
                ),
            ),
        ),
    )

    label: PropertySlot[str | None] = property(
        meaning=Meaning(
            claims=(
                Claim(
                    "The name a source writes for the molecule; a display handle, not "
                    "an identifier."
                ),
            ),
        ),
    )

    namespace: PropertySlot[str] = property(
        meaning=Meaning(
            claims=(
                Claim(
                    "The accession system the molecule's key is drawn from, such as "
                    "UniProt, HGNC, miRBase, ChEBI or a complex resource."
                ),
            ),
        ),
    )
