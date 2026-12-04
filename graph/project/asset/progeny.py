"""The pathway weights a signalling-pathway resource states for each gene."""

from pathlib import Path

from ekatlas import (
    Asset, AssetAuthority, AssetLayout, AssetOptions, AssetProfile, Claim,
    Limitation, Meaning, Purpose,
)

SOURCES = Path(__file__).parents[3] / "sources" / "progeny"


class Progeny(Asset):

    options = AssetOptions(
        name="progeny",
        version="unversioned",
        profile=AssetProfile(
            subject=(
                "the pathway weights a signalling-pathway resource states for a gene"
            ),
            coverage=(
                "one row per gene and pathway, with the weight and the p-value the "
                "resource states"
            ),
            authority=AssetAuthority.PRIMARY,
            basis=(
                "a signalling-pathway resource shipped as one R data file, one data "
                "frame of gene, pathway, weight and p-value"
            ),
        ),
        layout=AssetLayout(
            kind="rdata",
            locator=str(SOURCES),
            format="rdata",
            members={"progeny_rows": "human__model_human_full.rda"},
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Read the pathway weights the resource states, one row per gene and "
                "pathway, so a consumer can follow a gene to the pathways it "
                "contributes to and by how much.",
                limitations=(
                    Limitation(
                        "The resource ships one file per organism; the graph reads "
                        "the human file and leaves the mouse file."
                    ),
                    Limitation(
                        "The weight is the resource's own model coefficient and the "
                        "pathway is its own signature, carried as stated."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "One row is one gene and pathway, with the weight and the p-value "
                    "the resource states."
                ),
            ),
        ),
    )
