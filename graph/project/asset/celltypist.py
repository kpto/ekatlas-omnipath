"""The cell types and their marker genes a reference atlas states."""

from pathlib import Path

from ekatlas import (
    Asset, AssetAuthority, AssetLayout, AssetOptions, AssetProfile, Claim,
    Limitation, Meaning, Purpose,
)

SOURCES = Path(__file__).parents[3] / "sources" / "celltypist"


class Celltypist(Asset):

    options = AssetOptions(
        name="celltypist",
        version="unversioned",
        profile=AssetProfile(
            subject="the cell types a reference atlas states, with their marker genes",
            coverage=(
                "one row per cell type, with its name, its ontology identifier, its "
                "tissues and its curated marker genes"
            ),
            authority=AssetAuthority.PRIMARY,
            basis=(
                "a reference cell-type atlas shipped as one workbook, one row per cell "
                "type with its curated markers"
            ),
        ),
        layout=AssetLayout(
            kind="xlsx",
            locator=str(SOURCES),
            format="xlsx",
            members={"celltypist_rows": "url__encyclopedia_table.xlsx"},
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Read the cell types and their curated marker genes the atlas states, "
                "one row per cell type, so a consumer can follow a gene to the cell "
                "types it marks.",
                limitations=(
                    Limitation(
                        "The atlas states a cell type's markers as a list in one cell; "
                        "the graph expands it in a relation."
                    ),
                    Limitation(
                        "The cell type's ontology identifier is the atlas's own "
                        "reference; the graph does not publish that vocabulary, so it "
                        "reads the cell type's name."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "One row is one cell type, with its name, its ontology identifier "
                    "and its curated marker genes."
                ),
            ),
        ),
    )
