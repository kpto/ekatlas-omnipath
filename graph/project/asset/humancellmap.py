"""The subcellular-localization asset of one proteomic resource."""

from pathlib import Path

from ekatlas import (
    Asset, AssetAuthority, AssetLayout, AssetOptions, AssetProfile, Claim,
    Limitation, Meaning, Purpose,
)

SOURCES = Path(__file__).parents[3] / "sources" / "humancellmap"


class HumanCellMap(Asset):

    options = AssetOptions(
        name="humancellmap",
        version="unversioned",
        profile=AssetProfile(
            subject="the subcellular localization a proteomic resource states for each protein",
            coverage=(
                "one row per prey protein, with the localization the resource predicts "
                "and the identifiers it states for the protein"
            ),
            authority=AssetAuthority.PRIMARY,
            basis=(
                "a proximity-labelling resource's prey list, one row per protein with a "
                "predicted localization"
            ),
        ),
        layout=AssetLayout(
            kind="csv",
            locator=str(SOURCES),
            format="headered-text",
            properties={"delimiter": "\t", "all_varchar": "true"},
            members={"humancellmap_rows": "preys_url__preys-latest.txt"},
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Read the localization the resource predicts for each protein, one row "
                "per protein, so a consumer can read where a protein is predicted to "
                "reside.",
                limitations=(
                    Limitation(
                        "The localization is the resource's own prediction from a "
                        "proximity-labelling experiment, not a measurement."
                    ),
                    Limitation(
                        "The resource states two localization fields from two methods; "
                        "the graph reads the multi-localization field and leaves the "
                        "other."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "One row is one protein and the localization the resource states for "
                    "it."
                ),
            ),
        ),
    )
