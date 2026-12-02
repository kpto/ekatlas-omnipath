"""The cell-type marker asset of one marker resource."""

from pathlib import Path

from ekatlas import (
    Asset, AssetAuthority, AssetLayout, AssetOptions, AssetProfile, Claim,
    Limitation, Meaning, Purpose,
)

SOURCES = Path(__file__).parents[3] / "sources" / "panglaodb"


class Panglaodb(Asset):

    options = AssetOptions(
        name="panglaodb",
        version="unversioned",
        profile=AssetProfile(
            subject="the genes a resource marks as markers of a cell type",
            coverage=(
                "the human marker rows, one row per gene and cell type, with the organ "
                "and germ layer the resource states"
            ),
            authority=AssetAuthority.PRIMARY,
            basis=(
                "a curated marker list, one row per gene and cell type with the "
                "specificity it states"
            ),
        ),
        layout=AssetLayout(
            kind="csv",
            locator=str(SOURCES),
            format="headered-text",
            properties={
                "delimiter": "\t",
                "all_varchar": "true",
                # The rows are stated for one or both organisms; the graph reads the
                # rows stated for human.
                "where": "species LIKE '%Hs%'",
            },
            members={
                "panglaodb_rows": "url__PanglaoDB_markers_27_Mar_2020.tsv.gz"
            },
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Read the genes the resource marks as markers of a cell type, one row "
                "per gene and cell type, so a consumer can read which genes mark a cell "
                "type.",
                limitations=(
                    Limitation(
                        "The resource states a specificity for each marker and its "
                        "organ and germ layer; the graph reads the cell type and leaves "
                        "the specificity."
                    ),
                    Limitation(
                        "A cell type is the resource's own name and is stated in no "
                        "vocabulary the graph publishes."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "One row is one gene and one cell type the resource marks it for."
                ),
            ),
        ),
    )
