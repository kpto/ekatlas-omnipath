"""The curated pathway-commons interaction asset in simple interaction format."""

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

SOURCES = Path(__file__).parents[3] / "sources" / "pwcommons"


class PwCommons(Asset):

    options = AssetOptions(
        name="pwcommons",
        version="unversioned",
        profile=AssetProfile(
            subject="binary interactions between genes",
            coverage=(
                "human interactions a pathway database re-exports from many curated "
                "interaction resources, one row per pair"
            ),
            authority=AssetAuthority.DERIVED,
            basis=(
                "a pathway database's own re-export, one row per interacting pair in "
                "its simple interaction format"
            ),
        ),
        layout=AssetLayout(
            kind="csv",
            format="headered-text",
            properties={
                "delimiter": "\t",
                "header": "false",
                "filename": "true",
            },
            locator=str(SOURCES / "v12_*__*.sif.gz"),
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Read the interacting gene pairs a pathway database re-exports, one "
                "row per pair and relation.",
                limitations=(
                    Limitation(
                        "A row carries the pair, the relation name and the file it came "
                        "from; it carries no reference and no experimental system."
                    ),
                    Limitation(
                        "The files are re-exports of the curated resources the pathway "
                        "database merges; the graph reads them as one asserting source, "
                        "so a pair the pathway database re-exports twice is not counted "
                        "twice."
                    ),
                ),
            ),
            claims=(
                Claim("One row is one pair and one relation the file states."),
            ),
        ),
    )
