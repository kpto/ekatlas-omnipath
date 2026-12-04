"""The pathway regulations a curated cancer resource reports for regulators."""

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

SOURCES = Path(__file__).parents[3] / "sources" / "cpad"


class Cpad(Asset):

    options = AssetOptions(
        name="cpad",
        version="unversioned",
        profile=AssetProfile(
            subject="the pathway regulations a curated cancer resource reports",
            coverage=(
                "one row per curated statement, with the regulator, the pathway it "
                "affects, the direction, the cancer and the citation"
            ),
            authority=AssetAuthority.PRIMARY,
            basis=(
                "a curated cancer pathway resource, one row per reported regulation"
            ),
        ),
        layout=AssetLayout(
            kind="csv",
            locator=str(SOURCES),
            format="headered-text",
            properties={
                "strict_mode": "false",
                "null_padding": "true",
                # The file mixes encodings: most rows are ascii and some drug names
                # carry latin-1 bytes, so the whole file is read as latin-1.
                "encoding": "latin-1",
            },
            members={"cpad_rows": "url__CPAD-data.txt"},
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Read the pathway regulations a curated cancer resource reports, one "
                "row per statement, so a consumer can read which regulator a study "
                "reports affecting which pathway, in which cancer and on what evidence.",
                limitations=(
                    Limitation(
                        "The regulator is written as a name that may denote a gene, a "
                        "drug or a microRNA; a relation keeps the rows whose regulator "
                        "the graph already names as a gene."
                    ),
                    Limitation(
                        "The resource states no pathway identifier for most rows; the "
                        "pathway is carried by the name it writes."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "One row is one regulator, pathway, direction and cancer a study "
                    "reports, with its citation."
                ),
            ),
        ),
    )
