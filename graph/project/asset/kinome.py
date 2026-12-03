"""The kinase classification asset of one curated resource."""

from pathlib import Path

from ekatlas import (
    Asset, AssetAuthority, AssetLayout, AssetOptions, AssetProfile, Claim,
    Limitation, Meaning, Purpose,
)

SOURCES = Path(__file__).parents[3] / "sources" / "kinome"


class Kinome(Asset):

    options = AssetOptions(
        name="kinome",
        version="unversioned",
        profile=AssetProfile(
            subject="the classification a curated resource gives each human kinase",
            coverage=(
                "one row per kinase, with its group, family and subfamily and the "
                "identifiers the resource states"
            ),
            authority=AssetAuthority.PRIMARY,
            basis=(
                "a curated kinase catalogue in a legacy workbook, one row per kinase"
            ),
        ),
        layout=AssetLayout(
            kind="xls",
            locator=str(SOURCES),
            format="xls",
            properties={"sheet": "Sheet1"},
            members={"kinome_rows": "rescued__Kincat_Hsap.08.02.xls"},
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Read the classification the resource gives each kinase, one row per "
                "kinase, so a consumer can read which family a kinase belongs to.",
                limitations=(
                    Limitation(
                        "The classification is the resource's own; the graph reads the "
                        "name, group, family and subfamily and leaves the sequences and "
                        "the further identifier columns."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "One row is one kinase and the group, family and subfamily the "
                    "resource assigns it."
                ),
            ),
        ),
    )
