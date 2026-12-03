"""The pathway interaction asset of one curated resource."""

from pathlib import Path

from ekatlas import (
    Asset, AssetAuthority, AssetLayout, AssetOptions, AssetProfile, Claim,
    Limitation, Meaning, Purpose,
)

SOURCES = Path(__file__).parents[3] / "sources" / "alzpathway"


class Alzpathway(Asset):

    options = AssetOptions(
        name="alzpathway",
        version="unversioned",
        profile=AssetProfile(
            subject="the protein interactions a curated map of one disease records",
            coverage=(
                "one row per pair of proteins the map records as interacting, with the "
                "interaction kind and the references it cites"
            ),
            authority=AssetAuthority.PRIMARY,
            basis=(
                "a curated disease-pathway map, one row per interacting pair with a "
                "kind and a reference list"
            ),
        ),
        layout=AssetLayout(
            kind="csv",
            locator=str(SOURCES),
            format="headered-text",
            properties={"delimiter": "\t", "header": "false", "all_varchar": "true"},
            members={"alzpathway_rows": "url__alzpw-ppi.csv"},
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Read the pairs the map records as interacting, one row per pair, so a "
                "consumer can follow what binds what in the disease the map covers.",
                limitations=(
                    Limitation(
                        "The file states no header, so the fields are fixed by position."
                    ),
                    Limitation(
                        "The map records the pair and a kind; it states no direction and "
                        "no effect.",
                    ),
                ),
            ),
            claims=(
                Claim(
                    "One row is one interacting pair, its kind and its reference list."
                ),
            ),
        ),
    )
