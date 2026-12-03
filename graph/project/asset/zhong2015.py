"""The cancer-associated molecules a curated census states."""

from pathlib import Path

from ekatlas import (
    Asset, AssetAuthority, AssetLayout, AssetOptions, AssetProfile, Claim,
    Limitation, Meaning, Purpose,
)

SOURCES = Path(__file__).parents[3] / "sources" / "zhong2015"


class Zhong2015(Asset):

    options = AssetOptions(
        name="zhong2015",
        version="unversioned",
        profile=AssetProfile(
            subject="the cancer-associated molecules one census states",
            coverage=(
                "one row per human gene the census classifies, with its class, its "
                "name and the evidence it counts"
            ),
            authority=AssetAuthority.PRIMARY,
            basis=(
                "a curated census of cancer-associated molecules, one row per gene "
                "with its class code, its full name and the evidence counts"
            ),
        ),
        layout=AssetLayout(
            kind="csv",
            locator=str(SOURCES),
            format="headered-text",
            properties={
                "delimiter": "\t",
                "all_varchar": "true",
            },
            members={"zhong2015_rows": "url__zhong2015_S1.tsv"},
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Read the genes the census classifies as cancer-associated, one row per "
                "gene with the class it states and its full name, so a consumer can "
                "follow which genes a census places among cancer molecules.",
                limitations=(
                    Limitation(
                        "The class the file states is a short code the census defines in "
                        "its own text; the file ships no legend, so the graph carries the "
                        "code as the census writes it."
                    ),
                    Limitation(
                        "The census lists one class per gene; a gene the census gives "
                        "another class supplies one row per class."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "One row is one gene the census classifies, with its class, its "
                    "full name and the evidence counts it states."
                ),
            ),
        ),
    )
