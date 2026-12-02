"""The interaction-table asset of one curated interaction map."""

from pathlib import Path

from ekatlas import (
    Asset, AssetAuthority, AssetLayout, AssetOptions, AssetProfile, Claim,
    Limitation, Meaning, Purpose,
)

SOURCES = Path(__file__).parents[3] / "sources" / "acsn"


class AcsnPpi(Asset):

    options = AssetOptions(
        name="acsn_ppi",
        version="unversioned",
        profile=AssetProfile(
            subject="the entity pairs a curated interaction map relates",
            coverage=(
                "one row per entity pair, with the interaction type the map assigns and "
                "the publications behind it"
            ),
            authority=AssetAuthority.PRIMARY,
            basis=(
                "the map's interaction table, one row per pair of entity names with a "
                "type and a reference list"
            ),
        ),
        layout=AssetLayout(
            kind="csv",
            locator=str(SOURCES),
            format="headered-text",
            properties={"delimiter": "\t", "header": "false", "all_varchar": "true"},
            members={"acsn_ppi_rows": "ppi__acsn_ppi.txt"},
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Read the entity pairs the map relates, one row per pair, with the "
                "interaction type and the publications, so a consumer can follow what "
                "acts on what.",
                limitations=(
                    Limitation(
                        "The names are entities, not molecules; a relation resolves each "
                        "name to the genes it stands for."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "One row is one entity pair, interaction type and reference list the "
                    "map states."
                ),
            ),
        ),
    )
