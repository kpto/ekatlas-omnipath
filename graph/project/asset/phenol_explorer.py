"""The compounds a food-composition resource lists, with their cross-references."""

from pathlib import Path

from ekatlas import (
    Asset, AssetAuthority, AssetLayout, AssetOptions, AssetProfile, Claim,
    Limitation, Meaning, Purpose,
)

SOURCES = Path(__file__).parents[3] / "sources" / "phenol_explorer"


class PhenolExplorer(Asset):

    options = AssetOptions(
        name="phenol_explorer",
        version="unversioned",
        profile=AssetProfile(
            subject="the compounds a food-composition resource lists",
            coverage=(
                "one row per compound, with its class and the ChEBI and PubChem "
                "identifiers it states"
            ),
            authority=AssetAuthority.PRIMARY,
            basis=(
                "a food-composition resource shipped as an archive of tables; the graph "
                "reads the compound table, one row per compound"
            ),
        ),
        layout=AssetLayout(
            kind="csv",
            locator=str(SOURCES),
            format="headered-text",
            properties={
                "delimiter": ",",
                "member": "compounds.csv",
                # The identifiers are numbers in some rows and blank in others.
                "all_varchar": "true",
            },
            members={
                "phenol_compound_rows": "compounds.csv.zip__compounds.csv.zip"
            },
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Read the compounds the resource lists, one row per compound with the "
                "ChEBI and PubChem identifiers it states, so a consumer can resolve one "
                "compound's identifiers onto each other.",
                limitations=(
                    Limitation(
                        "The resource states the compound's chemistry and its "
                        "cross-references; the graph reads the identifiers and leaves the "
                        "formula and classification."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "One row is one compound, with its ChEBI and PubChem identifiers."
                ),
            ),
        ),
    )
