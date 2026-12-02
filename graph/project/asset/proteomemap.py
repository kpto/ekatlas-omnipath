"""The curated protein-level expression matrix asset."""

from pathlib import Path

from ekatlas import (
    Asset, AssetAuthority, AssetLayout, AssetOptions, AssetProfile, Claim,
    Limitation, Meaning, Purpose,
)

SOURCES = Path(__file__).parents[3] / "sources" / "proteomemap"


class ProteomeMap(Asset):

    options = AssetOptions(
        name="proteomemap",
        version="unversioned",
        profile=AssetProfile(
            subject="protein abundance across human tissues",
            coverage="one row per protein with an abundance the resource states for each of its tissues",
            authority=AssetAuthority.PRIMARY,
            basis="a resource's protein-level matrix, one row per protein and one column per tissue",
        ),
        layout=AssetLayout(
            kind="csv",
            locator=str(SOURCES),
            format="headered-text",
            properties={"delimiter": ",", "all_varchar": "true"},
            members={"proteomemap_expression": "url__HPM_protein_level_expression_matrix_Kim_et_al_052914.csv"},
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Read the abundance the resource states for a protein in each tissue, so a consumer can read where a protein is abundant.",
                limitations=(
                    Limitation("The matrix states one measurement per tissue in a column; the graph reads each column as one claim about the protein and the tissue, which is a relation's work and not the decode's."),
                    Limitation("A value is the resource's own measurement in its own unit, and the graph reads it as stated."),
                ),
            ),
            claims=(Claim("One row is one protein and the abundance the resource states for it in each tissue."),),
        ),
    )
