"""The reactions a protein participates in, as a reaction resource states them."""

from pathlib import Path

from ekatlas import (
    Asset, AssetAuthority, AssetLayout, AssetOptions, AssetProfile, Claim,
    Limitation, Meaning, Purpose,
)

SOURCES = Path(__file__).parents[3] / "sources" / "rhea"


class Rhea(Asset):

    options = AssetOptions(
        name="rhea",
        version="unversioned",
        profile=AssetProfile(
            subject="the reactions a protein participates in, as a reaction resource states them",
            coverage=(
                "one row per reaction and participant, with the reaction's identifier, "
                "its direction and the participant's accession"
            ),
            authority=AssetAuthority.PRIMARY,
            basis=(
                "a curated reaction resource shipped as its protein cross-reference "
                "table, one row per reaction participant"
            ),
        ),
        layout=AssetLayout(
            kind="csv",
            locator=str(SOURCES),
            format="headered-text",
            properties={"delimiter": "\t"},
            members={
                "rhea_links": "rhea2uniprot__rhea2uniprot.tsv"
            },
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Read the reaction participants the resource states, one row per "
                "reaction and participant, so a consumer can follow a protein to the "
                "reactions the resource places it in.",
                limitations=(
                    Limitation(
                        "The resource states a participant's accession and the reaction's "
                        "direction, not whether the participant is a substrate or a "
                        "product of the reaction."
                    ),
                    Limitation(
                        "The resource covers reactions across all organisms; the graph "
                        "reads each participant by its accession with no species."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "One row is one reaction and participant, with the reaction's "
                    "identifier, direction and master identifier and the participant's "
                    "accession."
                ),
            ),
        ),
    )
