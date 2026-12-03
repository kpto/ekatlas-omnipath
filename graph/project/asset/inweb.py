"""The integrated-interactome asset of one resource."""

from pathlib import Path

from ekatlas import (
    Asset, AssetAuthority, AssetLayout, AssetOptions, AssetProfile, Claim,
    Limitation, Meaning, Purpose,
)

SOURCES = Path(__file__).parents[3] / "sources" / "inweb"


class Inweb(Asset):

    options = AssetOptions(
        name="inweb",
        version="unversioned",
        profile=AssetProfile(
            subject="the human protein interactions an integrated resource records",
            coverage=(
                "one row per gene pair, with the confidence score and the "
                "contributing set the resource states"
            ),
            authority=AssetAuthority.PRIMARY,
            basis=(
                "an integrated human interactome shipped as one serialised R object, "
                "one row per gene pair with its score and set"
            ),
        ),
        layout=AssetLayout(
            kind="rdata",
            locator=str(SOURCES),
            format="rdata",
            members={"inweb_rows": "url__inweb_table.rda"},
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Read the gene pairs the resource records as interacting, one row per "
                "pair, so a consumer can follow what binds what.",
                limitations=(
                    Limitation(
                        "The resource integrates several sets and states its own "
                        "confidence score for each pair; the graph reads the pair and "
                        "the set, not the score."
                    ),
                    Limitation(
                        "A pair is the resource's integrated claim, not one "
                        "independent observation."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "One row is one gene pair and the contributing set the resource "
                    "records."
                ),
            ),
        ),
    )
