"""The regulatory elements a regulatory-annotation resource states per gene."""

from pathlib import Path

from ekatlas import (
    Asset, AssetAuthority, AssetLayout, AssetOptions, AssetProfile, Claim,
    Limitation, Meaning, Purpose,
)

SOURCES = Path(__file__).parents[3] / "sources" / "oreganno"


class Oreganno(Asset):

    options = AssetOptions(
        name="oreganno",
        version="2016_01_19",
        profile=AssetProfile(
            subject="the regulatory elements a resource associates with genes",
            coverage=(
                "one row per regulatory element, with the gene it is associated with, "
                "the element's type, its species and the publication"
            ),
            authority=AssetAuthority.PRIMARY,
            basis=(
                "a curated regulatory-annotation resource shipped as one delimited "
                "table, one row per element and build"
            ),
        ),
        layout=AssetLayout(
            kind="csv",
            locator=str(SOURCES),
            format="headered-text",
            properties={
                "delimiter": "\t",
                # The file's last row is short; the read keeps the rows that comply.
                "ignore_errors": "true",
            },
            members={
                "oreganno_rows": (
                    "url_rescued__ORegAnno_Combined_2016.01.19.tsv"
                )
            },
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Read the regulatory elements the resource states, one row per element "
                "with the gene it is associated with, its type and the publication, so a "
                "consumer can follow which regulatory elements a resource records near a "
                "gene.",
                limitations=(
                    Limitation(
                        "The resource states an element's position, type and evidence; "
                        "the graph reads the associated gene, the type and the "
                        "publication and leaves the coordinates."
                    ),
                    Limitation(
                        "A row is stated once per genome build; the graph reads the "
                        "element once however many builds it states."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "One row is one regulatory element, with the gene it is associated "
                    "with, its type, its species and its publication."
                ),
            ),
        ),
    )
