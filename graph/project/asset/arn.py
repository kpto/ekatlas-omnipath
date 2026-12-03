"""The curated interaction asset of one pathway resource."""

from pathlib import Path

from ekatlas import (
    Asset, AssetAuthority, AssetLayout, AssetOptions, AssetProfile, Claim,
    Limitation, Meaning, Purpose,
)

SOURCES = Path(__file__).parents[3] / "sources" / "arn"


class Arn(Asset):

    options = AssetOptions(
        name="arn",
        version="unversioned",
        profile=AssetProfile(
            subject="the protein interactions a curated resource records",
            coverage=(
                "one row per pair of accessions the resource records as related, with "
                "the evidence features it states and the publication"
            ),
            authority=AssetAuthority.PRIMARY,
            basis=(
                "a curated interaction resource, one row per pair of accessions with "
                "evidence features and a reference"
            ),
        ),
        layout=AssetLayout(
            kind="csv",
            locator=str(SOURCES),
            format="headered-text",
            properties={"delimiter": ",", "header": "false", "all_varchar": "true"},
            members={"arn_rows": "url__arn_curated.csv"},
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Read the pairs the resource records, one row per pair, so a consumer "
                "can follow what binds what.",
                limitations=(
                    Limitation(
                        "The file states no header and no column names, so the fields "
                        "are fixed by position and the evidence features are read as "
                        "stated."
                    ),
                    Limitation(
                        "The pair is the resource's own record; it states no direction "
                        "and no effect.",
                    ),
                ),
            ),
            claims=(
                Claim("One row is one pair of accessions and its reference."),
            ),
        ),
    )
