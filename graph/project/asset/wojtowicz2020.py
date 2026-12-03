"""The protein pairs a signalling screen states, with its binding call."""

from pathlib import Path

from ekatlas import (
    Asset, AssetAuthority, AssetLayout, AssetOptions, AssetProfile, Claim,
    Limitation, Meaning, Purpose,
)

SOURCES = Path(__file__).parents[3] / "sources" / "wojtowicz2020"


class Wojtowicz2020(Asset):

    options = AssetOptions(
        name="wojtowicz2020",
        version="unversioned",
        profile=AssetProfile(
            subject="the protein pairs a signalling screen tests and the binding call it states",
            coverage=(
                "one row per tested pair, with the two proteins' gene names, the "
                "replicate measurements and the screen's binding call"
            ),
            authority=AssetAuthority.PRIMARY,
            basis=(
                "a protein-protein interaction screen shipped as one workbook, one row "
                "per tested pair with its measurements and binding call"
            ),
        ),
        layout=AssetLayout(
            kind="xlsx",
            locator=str(SOURCES),
            format="xlsx",
            members={
                "wojtowicz_rows": "url_rescued__wojtowicz2020-mmc4.xlsx"
            },
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Read the protein pairs the screen tests, one row per pair with the two "
                "proteins' gene names and the binding call the screen states, so a "
                "consumer can follow the pairs a screen found to bind.",
                limitations=(
                    Limitation(
                        "The screen states the pair with its own measurements and a "
                        "binding call; the graph reads the call and the gene names and "
                        "leaves the measurements."
                    ),
                    Limitation(
                        "A few pairs state a non-human construct; the graph reads the "
                        "pairs whose partners are gene symbols."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "One row is one tested protein pair, with the two gene names and the "
                    "screen's binding call."
                ),
            ),
        ),
    )
