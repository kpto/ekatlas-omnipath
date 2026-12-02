"""The pathway-participation asset of one pathway database."""

from pathlib import Path

from ekatlas import (
    Asset, AssetAuthority, AssetLayout, AssetOptions, AssetProfile, Claim,
    Limitation, Meaning, Purpose,
)

SOURCES = Path(__file__).parents[3] / "sources" / "reactome"


class ReactomeMembers(Asset):

    options = AssetOptions(
        name="reactome_members",
        version="unversioned",
        profile=AssetProfile(
            subject="the proteins a pathway database places in each pathway",
            coverage=(
                "the human rows of the mapping, one row per protein, pathway and the "
                "evidence class it rests on"
            ),
            authority=AssetAuthority.PRIMARY,
            basis=(
                "a pathway database's protein-to-pathway mapping, one row per protein "
                "and pathway with the pathway's name and the evidence class"
            ),
        ),
        layout=AssetLayout(
            kind="csv",
            locator=str(SOURCES),
            format="headered-text",
            properties={
                "delimiter": "\t",
                # The file states no header, so the columns are fixed by position.
                "header": "false",
                "all_varchar": "true",
                # The file mixes organisms; the graph reads the human rows.
                "where": "species = 'Homo sapiens'",
            },
            members={"reactome_member_rows": "uniprot2all__UniProt2Reactome_All_Levels.txt"},
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Read the proteins the database places in each pathway, one row per "
                "protein and pathway, so a consumer can follow a protein to the "
                "pathways that place it.",
                limitations=(
                    Limitation(
                        "The mapping states membership only: no reaction, order, "
                        "direction or species beyond the row's own."
                    ),
                    Limitation(
                        "The graph reads the human slice only; a row for another "
                        "organism is not read."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "One row is one protein, pathway and evidence class the database "
                    "states."
                ),
            ),
        ),
    )
