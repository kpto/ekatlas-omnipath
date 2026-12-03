"""The endocrine genes a hormone-to-cell atlas classifies."""

from pathlib import Path

from ekatlas import (
    Asset, AssetAuthority, AssetLayout, AssetOptions, AssetProfile, Claim,
    Limitation, Meaning, Purpose,
)

SOURCES = Path(__file__).parents[3] / "sources" / "hormone2cell"


class Hormone2cell(Asset):

    options = AssetOptions(
        name="hormone2cell",
        version="unversioned",
        profile=AssetProfile(
            subject="the endocrine genes a hormone-to-cell atlas classifies",
            coverage=(
                "one row per gene the atlas classifies, with its category and whether "
                "the atlas includes it, from the atlas's endocrine-gene sheet"
            ),
            authority=AssetAuthority.PRIMARY,
            basis=(
                "a hormone-to-cell atlas shipped as one workbook of tables; the graph "
                "reads the endocrine-gene sheet, one row per gene"
            ),
        ),
        layout=AssetLayout(
            kind="xlsx",
            locator=str(SOURCES),
            format="xlsx",
            properties={
                "sheet": "xl/worksheets/sheet5.xml",
                # The sheet states a title and a blank row above the field header.
                "skip": "2",
            },
            members={
                "hormone2cell_rows": (
                    "hormone2cell_s1_to_s6.xlsx__hormone2cell_s1_to_s6.xlsx"
                )
            },
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Read the genes the atlas classifies as endocrine, one row per gene with "
                "its category, so a consumer can follow which genes an atlas gathers as "
                "hormones and receptors.",
                limitations=(
                    Limitation(
                        "The atlas states the category as its own word (a hormone or a "
                        "receptor); the graph carries it as stated."
                    ),
                    Limitation(
                        "The graph reads the endocrine-gene sheet and leaves the atlas's "
                        "other sheets."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "One row is one gene the atlas classifies, with its category and "
                    "identifier."
                ),
            ),
        ),
    )
