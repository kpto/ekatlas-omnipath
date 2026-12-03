"""The matrisome membership asset of one curated resource."""

from pathlib import Path

from ekatlas import (
    Asset, AssetAuthority, AssetLayout, AssetOptions, AssetProfile, Claim,
    Limitation, Meaning, Purpose,
)

SOURCES = Path(__file__).parents[3] / "sources" / "matrisome"


class Matrisome(Asset):

    options = AssetOptions(
        name="matrisome",
        version="unversioned",
        profile=AssetProfile(
            subject="the genes a curated resource assigns to the extracellular matrix",
            coverage=(
                "one row per human matrisome gene, with its division, category and the "
                "identifiers the resource states"
            ),
            authority=AssetAuthority.PRIMARY,
            basis=(
                "a curated matrisome master list in a legacy workbook, one row per gene"
            ),
        ),
        layout=AssetLayout(
            kind="xls",
            locator=str(SOURCES),
            format="xls",
            properties={"sheet": "MasterList_Hs"},
            members={"matrisome_rows": "hs__matrisome_hs_masterlist.xls"},
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Read the genes the resource assigns to the matrisome, one row per "
                "gene, so a consumer can read which part of the matrix a gene belongs "
                "to.",
                limitations=(
                    Limitation(
                        "The assignment is the resource's own curation; the graph reads "
                        "the division, category and symbol and leaves the name, "
                        "synonyms and cross-reference lists."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "One row is one gene and the division and category the resource "
                    "assigns it."
                ),
            ),
        ),
    )
