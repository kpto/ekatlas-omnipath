"""The ligand-receptor asset of one integrated resource."""

from pathlib import Path

from ekatlas import (
    Asset, AssetAuthority, AssetLayout, AssetOptions, AssetProfile, Claim,
    Limitation, Meaning, Purpose,
)

SOURCES = Path(__file__).parents[3] / "sources" / "connectomedb"


class ConnectomeDb(Asset):

    options = AssetOptions(
        name="connectomedb",
        version="unversioned",
        profile=AssetProfile(
            subject="the ligand-receptor pairs an integrated resource records",
            coverage=(
                "one row per interaction, with the human ligand and receptor symbols "
                "the resource states and the locations it places them in"
            ),
            authority=AssetAuthority.DERIVED,
            basis=(
                "an integrated ligand-receptor database, one row per interaction with "
                "the human symbols of both sides"
            ),
        ),
        layout=AssetLayout(
            kind="csv",
            locator=str(SOURCES),
            format="headered-text",
            properties={"delimiter": ",", "all_varchar": "true"},
            members={
                "connectomedb_rows": (
                    "connectomedb_all_species_interactions.csv__all_species.csv"
                )
            },
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Read the ligand-receptor pairs the resource records, one row per "
                "interaction, so a consumer can follow which ligand a receptor is "
                "paired with.",
                limitations=(
                    Limitation(
                        "The resource integrates several sources and states an evidence "
                        "type and a summary; the graph reads the pair and the locations "
                        "and leaves the evidence and the summary."
                    ),
                    Limitation(
                        "The row is stated for one organism; the graph reads the human "
                        "symbols the row states, so the same human pair stated for "
                        "several organisms is one pair."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "One row is one interaction and the human symbols the resource "
                    "states for both sides."
                ),
            ),
        ),
    )
