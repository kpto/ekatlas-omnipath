"""The human transcription factors a curated census lists."""

from pathlib import Path

from ekatlas import (
    Asset, AssetAuthority, AssetLayout, AssetOptions, AssetProfile, Claim,
    Limitation, Meaning, Purpose,
)

SOURCES = Path(__file__).parents[3] / "sources" / "lambert2018"


class Lambert2018(Asset):

    options = AssetOptions(
        name="lambert2018",
        version="unversioned",
        profile=AssetProfile(
            subject="the human transcription factors a curated census lists",
            coverage=(
                "one row per gene the census assesses, with its identifier, its symbol, "
                "its DNA-binding domain and the census's assessment"
            ),
            authority=AssetAuthority.PRIMARY,
            basis=(
                "a curated census of human transcription factors shipped as one "
                "workbook, one row per assessed gene"
            ),
        ),
        layout=AssetLayout(
            kind="xlsx",
            locator=str(SOURCES),
            format="xlsx",
            properties={
                "sheet": "xl/worksheets/sheet2.xml",
                # The sheet states a group header above the field header.
                "skip": "1",
            },
            members={
                "lambert_tf_rows": "s1_rescued__lambert2018-supplementary-S1.xlsx"
            },
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Read the genes the census assesses as transcription factors, one row "
                "per gene with its DNA-binding domain and assessment, so a consumer can "
                "follow which genes a census places among transcription factors.",
                limitations=(
                    Limitation(
                        "The census assesses each gene with a DNA-binding domain and an "
                        "evidence assessment; the graph reads the symbol and the domain "
                        "and leaves the assessment columns."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "One row is one gene the census assesses, with its identifier, symbol "
                    "and DNA-binding domain."
                ),
            ),
        ),
    )
