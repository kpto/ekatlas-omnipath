"""The curated adhesion component list asset."""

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

SOURCES = Path(__file__).parents[3] / "sources" / "adhesome"


class AdhesomeComponents(Asset):

    options = AssetOptions(
        name="adhesome_components",
        version="unversioned",
        profile=AssetProfile(
            subject="proteins the adhesion resource catalogues, with their identifiers",
            coverage=(
                "the resource's component list, one row per protein with its gene "
                "symbol, its two identifiers and its functional category"
            ),
            authority=AssetAuthority.PRIMARY,
            basis=(
                "a curated resource's component table, one row per protein with its "
                "symbol, gene identifier, accession and functional category"
            ),
        ),
        layout=AssetLayout(
            kind="csv",
            locator=str(SOURCES),
            format="headered-text",
            properties={"delimiter": ","},
            members={"adhesome_components": "components__components.csv"},
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Read the proteins the resource catalogues, one row each, so a "
                "consumer can resolve a protein's symbol, gene identifier and "
                "accession onto one another and read the category the resource places "
                "it in.",
                limitations=(
                    Limitation(
                        "The table states the protein's name and synonyms too; the "
                        "graph does not read them."
                    ),
                    Limitation(
                        "The table states whether a protein is intrinsic to or "
                        "associated with the adhesion machinery; the graph does not "
                        "read that flag yet."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "One row is one protein with the symbol, gene identifier, "
                    "accession and functional category the resource states for it."
                ),
            ),
        ),
    )
