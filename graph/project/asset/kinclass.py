"""The kinase classification a curated kinome resource states."""

from pathlib import Path

from ekatlas import (
    Asset, AssetAuthority, AssetLayout, AssetOptions, AssetProfile, Claim,
    Limitation, Meaning, Purpose,
)

SOURCES = Path(__file__).parents[3] / "sources" / "kinclass"


class Kinclass(Asset):

    options = AssetOptions(
        name="kinclass",
        version="unversioned",
        profile=AssetProfile(
            subject="the kinase class a curated kinome resource states for each kinase",
            coverage=(
                "one row per kinase, with its symbol, its group, its family and its "
                "subfamily"
            ),
            authority=AssetAuthority.PRIMARY,
            basis=(
                "a curated kinome classification shipped as one delimited table with a "
                "prose header above its field header"
            ),
        ),
        layout=AssetLayout(
            kind="csv",
            locator=str(SOURCES),
            format="headered-text",
            properties={
                "delimiter": "\t",
                # The file's header states quoted multi-line names; the declared
                # fields are fixed by position and the read tolerates the rest.
                "header": "false",
                "skip": "1",
                "strict_mode": "false",
                "ignore_errors": "true",
            },
            members={"kinclass_rows": "rescued__kinase.com__Table_S2.txt"},
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Read the kinases the resource classifies, one row per kinase with its "
                "group, its family and its subfamily, so a consumer can follow a kinase "
                "to the family a resource places it in.",
                limitations=(
                    Limitation(
                        "The file states a prose header above its field header, so the "
                        "graph reads its fields by position."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "One row is one kinase, with its symbol, its group, its family and "
                    "its subfamily."
                ),
            ),
        ),
    )
