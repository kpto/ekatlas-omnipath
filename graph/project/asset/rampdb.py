"""A byte-identical copy of the metabolite database the graph reads."""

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

SOURCES = Path(__file__).parents[3] / "sources" / "rampdb"


class Rampdb(Asset):

    options = AssetOptions(
        name="rampdb",
        version="unversioned",
        profile=AssetProfile(
            subject="a copy of a metabolite database",
            coverage="the same bytes the graph reads as ramp",
            authority=AssetAuthority.REFERENCE,
            basis="a byte-identical copy of the database read as ramp",
        ),
        layout=AssetLayout(kind="sqlite", locator=str(SOURCES)),
        meaning=Meaning(
            purpose=Purpose(
                "Record that the catalogue lists the metabolite database twice: this "
                "directory holds a byte-identical copy of the database the graph reads "
                "as ramp, so the graph declares no second relation.",
                limitations=(
                    Limitation(
                        "The directory states nothing the graph does not already read "
                        "from its byte-identical sibling; the ramp resource also ships a "
                        "small identifier-system index that names no molecule."
                    ),
                ),
            ),
            claims=(
                Claim("The directory is a byte-identical copy of the ramp database."),
            ),
        ),
    )
