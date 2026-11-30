"""The SIGNOR asset: curated, directed, signed actions between molecules."""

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

SOURCES = Path(__file__).parents[3] / "sources" / "signor"


class Signor(Asset):

    options = AssetOptions(
        name="signor",
        version="unversioned",
        profile=AssetProfile(
            subject="curated causal actions between molecules",
            coverage=(
                "a curated signalling set: molecules of several kinds, with an "
                "effect, a mechanism and the cell and tissue the curators recorded"
            ),
            authority=AssetAuthority.PRIMARY,
            basis="a literature-curated resource, one row per asserted action",
        ),
        layout=AssetLayout(
            kind="csv",
            locator=str(SOURCES),
            format="headered-text",
            properties={"delimiter": "\t"},
            members={"actions": "dl__download_entity.php"},
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Read the causal actions a curated resource asserts, with their "
                "effect, mechanism and reference.",
                limitations=(
                    Limitation(
                        "The rows mix identifier systems in one column, so a "
                        "molecule's identity is its accession together with the "
                        "system the row states."
                    ),
                    Limitation(
                        "The cell and tissue columns are the curators' own "
                        "annotations of the experiment, not a condition the "
                        "assertion holds in."
                    ),
                ),
            ),
        ),
    )
