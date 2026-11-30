"""The curated physical interaction asset in the standard exchange format."""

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

SOURCES = Path(__file__).parents[3] / "sources" / "innatedb"


class InnateDb(Asset):

    options = AssetOptions(
        name="innatedb",
        version="unversioned",
        profile=AssetProfile(
            subject="binary physical interactions between molecules",
            coverage=(
                "human and mouse physical interactions, one row per pair, detection "
                "method and reference"
            ),
            authority=AssetAuthority.PRIMARY,
            basis=(
                "a curated interaction resource in the standard exchange format, one "
                "row per interaction record"
            ),
        ),
        layout=AssetLayout(
            kind="csv",
            locator=str(SOURCES),
            format="mitab",
            properties={"delimiter": "\t"},
            members={"physical": "url__innatedb_ppi.mitab.gz"},
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Read the physical interactions a curated resource states in the "
                "standard exchange format, one row per pair and reference.",
                limitations=(
                    Limitation(
                        "The format carries a list of alternative identifiers per "
                        "participant; the relation reads the resource's own curator "
                        "identifier and leaves the alternative identifiers unread, so "
                        "a pair is keyed in the resource's own system."
                    ),
                    Limitation(
                        "The rows state human and mouse; an interaction carries no "
                        "direction and no sign."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "One row is one pair, detection method and reference the resource "
                    "records."
                ),
            ),
        ),
    )
