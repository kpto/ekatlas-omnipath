"""A byte-identical copy of the transcription-factor census the graph reads."""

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

SOURCES = Path(__file__).parents[3] / "sources" / "tfcensus"


class Tfcensus(Asset):

    options = AssetOptions(
        name="tfcensus",
        version="unversioned",
        profile=AssetProfile(
            subject="a copy of a transcription-factor census",
            coverage="the same bytes the graph reads as vaquerizales2009",
            authority=AssetAuthority.REFERENCE,
            basis="a byte-identical copy of the resource read as vaquerizales2009",
        ),
        layout=AssetLayout(kind="xls", locator=str(SOURCES)),
        meaning=Meaning(
            purpose=Purpose(
                "Record that the catalogue lists the transcription-factor census "
                "twice: this directory is a byte-identical copy of the one the graph "
                "reads as vaquerizales2009, so the graph declares no second relation.",
                limitations=(
                    Limitation(
                        "The directory states nothing the graph does not already read "
                        "from its byte-identical sibling."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "The directory is a byte-identical copy of the vaquerizales2009 "
                    "resource."
                ),
            ),
        ),
    )
