"""The published binary interactome workbook asset."""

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

SOURCES = Path(__file__).parents[3] / "sources" / "hiii14"


class Hiii14(Asset):

    options = AssetOptions(
        name="hiii14",
        version="unversioned",
        profile=AssetProfile(
            subject="binary protein interactions from a systematic screen",
            coverage=(
                "human protein pairs a systematic binary screen reports, with both "
                "participants' gene identifiers and the screens that found them"
            ),
            authority=AssetAuthority.PRIMARY,
            basis=(
                "a published screen workbook, one sheet of pairs and the screens each "
                "pair was found in"
            ),
        ),
        layout=AssetLayout(
            kind="xlsx",
            locator=str(SOURCES),
            format="xlsx",
            # The workbook holds several sheets; the pairs table is one of them, so
            # the sheet is declared rather than assumed to be the workbook's first.
            properties={"sheet": "xl/worksheets/sheet7.xml"},
            members={
                "screened_pairs": "url_rescued__rolland2014-human-interactome-II.xlsx"
            },
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Read the protein pairs a systematic binary screen reports, one row "
                "per pair, so the interaction layer can count a screened source.",
                limitations=(
                    Limitation(
                        "A row states a pair and how many screens found it; the graph "
                        "reads the pair and the screens count, not the scoring columns "
                        "of the other sheets."
                    ),
                    Limitation(
                        "A screen states that a pair was found in its assay, which is "
                        "not evidence that the two molecules meet in a cell."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "One row is one protein pair the screen reports, with both "
                    "participants' gene identifiers."
                ),
            ),
        ),
    )
