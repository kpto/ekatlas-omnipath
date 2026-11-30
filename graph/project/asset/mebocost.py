"""The metabolite-sensor pair asset."""

from pathlib import Path

from ekatlas import (
    Asset, AssetAuthority, AssetLayout, AssetOptions, AssetProfile, Claim,
    Limitation, Meaning, Purpose,
)

SOURCES = Path(__file__).parents[3] / "sources" / "mebocost"


class Mebocost(Asset):

    options = AssetOptions(
        name="mebocost",
        version="unversioned",
        profile=AssetProfile(
            subject="metabolites and the proteins that sense them",
            coverage="human genes, the metabolite each senses, and the evidence recorded",
            authority=AssetAuthority.DERIVED,
            basis="a curated resource, one row per gene and metabolite",
        ),
        layout=AssetLayout(
            kind="csv",
            locator=str(SOURCES),
            format="headered-text",
            properties={"delimiter": "\t"},
            members={"mebocost_sensors": "mebocost_human.tsv__human_met_sensor_update_Oct21_2025.tsv"},
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Read the metabolite-sensor pairs a curated resource states, one row per "
                "gene and metabolite.",
                limitations=(
                    Limitation("A row states no affinity and no condition."),
                    Limitation(
                        "Another curated resource states a similar relation; both are "
                        "read, each with its own source."
                    ),
                ),
            ),
            claims=(Claim("One row is one gene and the metabolite it senses."),),
        ),
    )
