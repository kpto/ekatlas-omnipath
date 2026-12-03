"""The predicted phosphosite asset of one phosphotyrosine resource."""

from pathlib import Path

from ekatlas import (
    Asset, AssetAuthority, AssetLayout, AssetOptions, AssetProfile, Claim,
    Limitation, Meaning, Purpose,
)

SOURCES = Path(__file__).parents[3] / "sources" / "li2012"


class Li2012(Asset):

    options = AssetOptions(
        name="li2012",
        version="unversioned",
        profile=AssetProfile(
            subject="the phosphotyrosine writers a resource predicts for each site",
            coverage=(
                "one row per substrate, position and predicted tyrosine-kinase writer, "
                "from the resource's predicted human set"
            ),
            authority=AssetAuthority.PRIMARY,
            basis=(
                "an in silico phosphotyrosine resource in a legacy workbook, one row "
                "per substrate position with a predicted writer"
            ),
        ),
        layout=AssetLayout(
            kind="xls",
            locator=str(SOURCES),
            format="xls",
            properties={"sheet": "File S2", "skip": "1"},
            members={"li2012_sites": "url_rescued__li2012-supplementary-S1-S5.xls"},
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Read the writer the resource predicts for each substrate position, one "
                "row per site, so a consumer can read which kinases a position is "
                "predicted to be written by.",
                limitations=(
                    Limitation(
                        "The writers are the resource's own prediction, a mix of single "
                        "kinases and kinase groups; the graph reads the writer as the "
                        "word the resource writes and not as a gene."
                    ),
                    Limitation(
                        "The workbook holds five sheets; the graph reads the predicted "
                        "human set and not the literature set or the family tables."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "One row is one substrate, position and predicted writer the resource "
                    "states."
                ),
            ),
        ),
    )
