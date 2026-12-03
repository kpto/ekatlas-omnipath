"""The drug cross-reference asset of one curated resource."""

from pathlib import Path

from ekatlas import (
    Asset, AssetAuthority, AssetLayout, AssetOptions, AssetProfile, Claim,
    Limitation, Meaning, Purpose,
)

SOURCES = Path(__file__).parents[3] / "sources" / "adrecs"


class AdrecsDrugInformation(Asset):

    options = AssetOptions(
        name="adrecs_drug_information",
        version="unversioned",
        profile=AssetProfile(
            subject="the identifiers a curated drug resource states for each drug",
            coverage=(
                "one row per drug, with its name, synonyms and the identifiers it "
                "carries in other systems"
            ),
            authority=AssetAuthority.REFERENCE,
            basis=(
                "a curated resource's drug table, one row per drug with its "
                "cross-references"
            ),
        ),
        layout=AssetLayout(
            kind="xlsx",
            locator=str(SOURCES),
            format="xlsx",
            members={"adrecs_drug_information": "drug_information__Drug_information.xlsx"},
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Read the identifiers the resource states for each drug, one row per "
                "drug, so a consumer can resolve the resource's drug key onto the "
                "systems the graph's other sources use.",
                limitations=(
                    Limitation(
                        "A cell states the resource's own cross-reference; a cell "
                        "without a value states that the resource carries none."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "One row is one drug and the identifiers the resource states in "
                    "other systems."
                ),
            ),
        ),
    )
