"""The validated-microRNA-target asset of one curated resource."""

from pathlib import Path

from ekatlas import (
    Asset, AssetAuthority, AssetLayout, AssetOptions, AssetProfile, Claim,
    Limitation, Meaning, Purpose,
)

SOURCES = Path(__file__).parents[3] / "sources" / "mirecords"


class MiRecords(Asset):

    options = AssetOptions(
        name="mirecords",
        version="unversioned",
        profile=AssetProfile(
            subject="the microRNA-target interactions one curated resource validates",
            coverage=(
                "one row per reported microRNA and target gene, with the experiment's "
                "reference, the organism and the reported effect"
            ),
            authority=AssetAuthority.PRIMARY,
            basis=(
                "a curated validated-interaction set in a legacy workbook, one row per "
                "reported pair"
            ),
        ),
        layout=AssetLayout(
            kind="xls",
            locator=str(SOURCES),
            format="xls",
            properties={"sheet": "miRecords_20130427"},
            members={"mirecords_rows": "url_rescued__miRecords_v4.xls"},
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Read the validated microRNA-target interactions the resource states, "
                "one row per pair, so a consumer can follow a microRNA to what it is "
                "reported to act on.",
                limitations=(
                    Limitation(
                        "A row is a curated reading of one publication; the graph reads "
                        "the pair, the organism, the reference and the reported effect "
                        "and leaves the reporter assays and site details."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "One row is one reported microRNA, target gene and reference."
                ),
            ),
        ),
    )
