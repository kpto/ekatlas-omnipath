"""The CollecTRI asset: transcription-factor to target-gene regulation rows."""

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

SOURCES = Path(__file__).parents[3] / "sources" / "collectri"


class CollecTri(Asset):

    options = AssetOptions(
        name="collectri",
        version="unversioned",
        profile=AssetProfile(
            subject="transcription factor to target gene regulations",
            coverage="human transcription factors and the target genes they regulate",
            authority=AssetAuthority.DERIVED,
            basis=(
                "a combined resource that merges several curated transcription "
                "factor target sets"
            ),
        ),
        layout=AssetLayout(
            kind="csv",
            locator=str(SOURCES),
            format="headered-text",
            properties={"delimiter": ","},
            members={"targets": "url__CollecTRI.csv"},
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Read the regulations a combined transcription-factor resource "
                "states for a consumer.",
                limitations=(
                    Limitation(
                        "The rows name molecules by gene symbol only, so the symbol is "
                        "the only key they carry."
                    ),
                    Limitation(
                        "The source is a merged set: its own resource and literature "
                        "columns state what it combined, not an independent "
                        "observation."
                    ),
                ),
            ),
        ),
    )
