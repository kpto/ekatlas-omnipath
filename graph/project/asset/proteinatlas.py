"""The normal-tissue expression asset."""

from pathlib import Path

from ekatlas import (
    Asset, AssetAuthority, AssetLayout, AssetOptions, AssetProfile, Claim,
    Limitation, Meaning, Purpose,
)

SOURCES = Path(__file__).parents[3] / "sources" / "proteinatlas"


class ProteinAtlas(Asset):

    options = AssetOptions(
        name="proteinatlas",
        version="unversioned",
        profile=AssetProfile(
            subject="protein expression in normal tissue",
            coverage="human genes, the tissue and cell type an antibody stained, and the level recorded",
            authority=AssetAuthority.PRIMARY,
            basis="a curated atlas, one row per gene, tissue and cell type",
        ),
        layout=AssetLayout(
            kind="xlsx",
            locator=str(SOURCES),
            format="headered-text",
            properties={"delimiter": "\t", "member": "normal_ihc_data.tsv"},
            members={"expression": "normal__normal_ihc_data.tsv.zip"},
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Read what a curated atlas records about a gene's expression in normal tissue, one row per gene, tissue and cell type.",
                limitations=(
                    Limitation(
                        "The row is one antibody stain in one cell type; it states a level as words and the graph reads the tissue, not the level or the reliability."
                    ),
                    Limitation(
                        "An absent stain is not evidence of no expression; the atlas records what it observed."
                    ),
                ),
            ),
            claims=(Claim("One row is one gene, tissue and cell type the atlas stained."),),
        ),
    )
