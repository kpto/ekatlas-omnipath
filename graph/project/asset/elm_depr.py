"""The motif identifiers a resource states it has renamed."""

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

SOURCES = Path(__file__).parents[3] / "sources" / "elm_depr"


class ElmDepr(Asset):

    options = AssetOptions(
        name="elm_depr",
        version="unversioned",
        profile=AssetProfile(
            subject="the motif identifiers a resource states it has renamed",
            coverage="one row per renamed identifier, with the old and the new one",
            authority=AssetAuthority.REFERENCE,
            basis=(
                "a resource's rename list, one row per old and new identifier after "
                "four comment lines"
            ),
        ),
        layout=AssetLayout(
            kind="csv",
            locator=str(SOURCES),
            format="headered-text",
            properties={
                "skip": "4",
                "quote": "\"",
                "strict_mode": "false",
            },
            members={"elm_renames": "url__browse_renamed.tsv"},
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Read the identifiers a motif resource states it has renamed, one row "
                "per old and new identifier, so a consumer holding an old identifier "
                "can reach the one the resource now uses.",
                limitations=(
                    Limitation(
                        "The resource states the identifiers only; the graph reads the "
                        "rename and not whether the old identifier is still defined."
                    ),
                ),
            ),
            claims=(
                Claim("One row is one old identifier and the new one it is renamed to."),
            ),
        ),
    )
