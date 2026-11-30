"""The curated transcription regulation asset."""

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

SOURCES = Path(__file__).parents[3] / "sources" / "htri"


class Htri(Asset):

    options = AssetOptions(
        name="htri",
        version="unversioned",
        profile=AssetProfile(
            subject="transcription factor to target gene regulations",
            coverage=(
                "human transcription factors and the target genes a curated resource "
                "records, with each participant's gene identifier and symbol"
            ),
            authority=AssetAuthority.PRIMARY,
            basis=(
                "a curated regulation resource, one row per pair, technique and "
                "publication"
            ),
        ),
        layout=AssetLayout(
            kind="csv",
            locator=str(SOURCES),
            format="headered-text",
            properties={"delimiter": ";"},
            members={"regulations": "url__HTRIdb.csv"},
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Read the transcription factor and target gene pairs a curated "
                "resource records, so the regulation layer can count another source.",
                limitations=(
                    Limitation(
                        "A row states the pair, the technique and the publication; the "
                        "graph reads one row per pair however many techniques support "
                        "it, so the technique and the reference are not carried."
                    ),
                    Limitation(
                        "The resource is a static release; a pair it does not state is "
                        "not evidence of absence."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "One row is one transcription factor and target gene pair, with "
                    "the technique and publication the resource records."
                ),
            ),
        ),
    )
