"""The curated transcription factor to microRNA regulation asset."""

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

SOURCES = Path(__file__).parents[3] / "sources" / "transmir"


class Transmir(Asset):

    options = AssetOptions(
        name="transmir",
        version="unversioned",
        profile=AssetProfile(
            subject="transcription factor to microRNA regulations",
            coverage=(
                "the resource's human literature-curated regulations, one row per "
                "transcription factor, microRNA, effect and publication"
            ),
            authority=AssetAuthority.PRIMARY,
            basis=(
                "a curated resource, one row per transcription factor, microRNA, "
                "effect word, publication and organism, with no header line"
            ),
        ),
        layout=AssetLayout(
            kind="csv",
            locator=str(SOURCES),
            format="headered-text",
            properties={
                "delimiter": "\t",
                "header": "false",
                "where": "organism = 'H.sapiens'",
            },
            members={"transmir_pairs": "url__hsa.tsv.gz"},
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Read the transcription factor to microRNA regulations the resource "
                "curates from publications, with the effect it reports and the "
                "publication it cites.",
                limitations=(
                    Limitation(
                        "The file covers the human literature-curated release; the "
                        "resource also publishes predicted regulations, which this "
                        "file does not hold."
                    ),
                    Limitation(
                        "Two columns between the pair and the effect read 'n/a' on "
                        "every row, so the file states no microRNA gene or transcript; "
                        "the graph reads the microRNA's name only."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "One row is one transcription factor, microRNA, effect word, "
                    "publication and organism the resource records."
                ),
            ),
        ),
    )
