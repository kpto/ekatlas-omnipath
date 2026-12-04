"""A byte-identical copy of the pathway collection the graph reads."""

from pathlib import Path

from ekatlas import (
    Asset,
    AssetAuthority,
    AssetLayout,
    AssetOptions,
    AssetProfile,
    Claim,
    Limitation,
    Meaning,
    Purpose,
)

SOURCES = Path(__file__).parents[3] / "sources" / "wikipw"


class Wikipw(Asset):

    options = AssetOptions(
        name="wikipw",
        version="unversioned",
        profile=AssetProfile(
            subject="a copy of a curated pathway collection",
            coverage="the same bytes the graph reads as wikipathways",
            authority=AssetAuthority.REFERENCE,
            basis="a byte-identical copy of the resource read as wikipathways",
        ),
        layout=AssetLayout(kind="csv", locator=str(SOURCES)),
        meaning=Meaning(
            purpose=Purpose(
                "Record that the catalogue lists the pathway collection twice: this "
                "directory is a byte-identical copy of the one the graph reads as "
                "wikipathways, so the graph declares no second relation.",
                limitations=(
                    Limitation(
                        "The directory states nothing the graph does not already read "
                        "from its byte-identical sibling."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "The directory is a byte-identical copy of the wikipathways resource."
                ),
            ),
        ),
    )
