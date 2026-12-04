"""A byte-identical copy of the PSI-MI vocabulary the graph reads."""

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

SOURCES = Path(__file__).parents[3] / "sources" / "psimi"


class Psimi(Asset):

    options = AssetOptions(
        name="psimi",
        version="unversioned",
        profile=AssetProfile(
            subject="a copy of the molecular-interaction vocabulary",
            coverage="the same bytes the graph reads as psi_mi",
            authority=AssetAuthority.REFERENCE,
            basis="a byte-identical copy of the resource read as psi_mi",
        ),
        layout=AssetLayout(kind="obo", locator=str(SOURCES)),
        meaning=Meaning(
            purpose=Purpose(
                "Record that the catalogue lists the molecular-interaction "
                "vocabulary twice: this directory is a byte-identical copy of the one "
                "the graph reads as psi_mi, so the graph declares no second relation.",
                limitations=(
                    Limitation(
                        "The directory states nothing the graph does not already read "
                        "from its byte-identical sibling."
                    ),
                ),
            ),
            claims=(
                Claim("The directory is a byte-identical copy of the psi_mi resource."),
            ),
        ),
    )
