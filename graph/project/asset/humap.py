"""The protein-complex asset of one integrated resource."""

from pathlib import Path

from ekatlas import (
    Asset, AssetAuthority, AssetLayout, AssetOptions, AssetProfile, Claim,
    Limitation, Meaning, Purpose,
)

SOURCES = Path(__file__).parents[3] / "sources" / "humap"


class Humap(Asset):

    options = AssetOptions(
        name="humap",
        version="unversioned",
        profile=AssetProfile(
            subject="the protein complexes an integrated resource predicts",
            coverage=(
                "one row per predicted complex across its two releases, with the "
                "subunits it lists, a confidence and the gene names"
            ),
            authority=AssetAuthority.PRIMARY,
            basis=(
                "an integrated complex resource's two releases as delimited files, one "
                "row per complex"
            ),
        ),
        layout=AssetLayout(
            kind="csv",
            locator=str(SOURCES),
            format="headered-text",
            properties={"delimiter": ",", "all_varchar": "true"},
            members={
                "humap2_complexes": "humap2_url__humap2_complexes_20200809.txt",
                "humap3_complexes": (
                    "humap3_url__hu.MAP3.0_complexes_wConfidenceScores_total15326_"
                    "wGenenames_20240922.csv"
                ),
            },
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Read the complexes the resource predicts across its releases, one row "
                "per complex, with the subunits it lists, so a consumer can follow a "
                "complex to its members.",
                limitations=(
                    Limitation(
                        "The complex is a prediction from integrated proteomic data, not "
                        "a curated or measured assembly."
                    ),
                    Limitation(
                        "The subunits are a space-separated list inside one column; the "
                        "graph splits the list, so its stated order is not membership "
                        "order or stoichiometry."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "One row is one predicted complex and the subunits the resource "
                    "lists for it."
                ),
            ),
        ),
    )
