"""The curated ligand-receptor pair asset with recorded locations."""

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

SOURCES = Path(__file__).parents[3] / "sources" / "cellinker_rescued"


class Cellinker(Asset):

    options = AssetOptions(
        name="cellinker",
        version="unversioned",
        profile=AssetProfile(
            subject="curated ligand-receptor pairs",
            coverage=(
                "human ligand and receptor pairs a curated resource states, with the "
                "location and the interaction type it records"
            ),
            authority=AssetAuthority.PRIMARY,
            basis="a curated resource, one row per ligand and receptor",
        ),
        layout=AssetLayout(
            kind="csv",
            locator=str(SOURCES),
            format="headered-text",
            properties={"delimiter": "\t"},
            members={"cellinker_pairs": "lr_human__Homo_20sapiens.txt"},
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Read the ligand-receptor pairs a curated resource states, one row per "
                "ligand and receptor, with the location it records for the ligand.",
                limitations=(
                    Limitation(
                        "A row states a pair, a location and an interaction type; the "
                        "graph reads the pair and the ligand's location, not the type "
                        "or the reference."
                    ),
                ),
            ),
            claims=(Claim("One row is one ligand and the receptor the resource pairs it with."),),
        ),
    )
