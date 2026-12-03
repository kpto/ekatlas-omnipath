"""The pathway-figure gene-set asset of one text-mining resource."""

from pathlib import Path

from ekatlas import (
    Asset, AssetAuthority, AssetLayout, AssetOptions, AssetProfile, Claim,
    Limitation, Meaning, Purpose,
)

SOURCES = Path(__file__).parents[3] / "sources" / "pfocr"


class Pfocr(Asset):

    options = AssetOptions(
        name="pfocr",
        version="unversioned",
        profile=AssetProfile(
            subject="the gene sets a pathway-figure resource extracts",
            coverage=(
                "one line per figure the resource reads, with its identifier, the "
                "pathway it names and the genes it places in it"
            ),
            authority=AssetAuthority.DERIVED,
            basis=(
                "a pathway-figure resource's gene-set export, one line per figure and "
                "a tab-separated list of gene identifiers"
            ),
        ),
        layout=AssetLayout(
            kind="gmt",
            locator=str(SOURCES),
            format="gmt",
            members={
                "pfocr_gene_sets": "gmt__pfocr-20260701-gmt-Homo_sapiens.gmt",
                "pfocr_chemical_sets": (
                    "chemical_gmt__pfocr-20260701-chemical-gmt-Homo_sapiens.gmt"
                ),
            },
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Read the gene sets the resource extracts from pathway figures, one "
                "line per figure, so a consumer can follow a gene to the pathway a "
                "figure places it in.",
                limitations=(
                    Limitation(
                        "A line is a gene set a figure yields, not a curated pathway; "
                        "the list states membership only, with no reaction, order or "
                        "direction."
                    ),
                    Limitation(
                        "The description states the pathway's name; the graph reads it "
                        "from there."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "One line is one figure with its identifier, description and gene "
                    "list."
                ),
            ),
        ),
    )
