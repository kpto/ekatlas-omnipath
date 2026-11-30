"""The motif instance asset."""

from pathlib import Path

from ekatlas import (
    Asset, AssetAuthority, AssetLayout, AssetOptions, AssetProfile, Claim,
    Limitation, Meaning, Purpose,
)

SOURCES = Path(__file__).parents[3] / "sources" / "elm_inst"


class ElmInst(Asset):

    options = AssetOptions(
        name="elm_inst",
        version="unversioned",
        profile=AssetProfile(
            subject="motif instances in proteins",
            coverage="protein accessions and the motif class an instance belongs to, with its position",
            authority=AssetAuthority.PRIMARY,
            basis="the resource's instance table, one row per instance",
        ),
        layout=AssetLayout(
            kind="csv",
            locator=str(SOURCES),
            format="headered-text",
            properties={
                "delimiter": "\t",
                "skip": "5",
                "strict_mode": "false",
                "null_padding": "true",
            },
            members={"elm_instances": "url__instances.tsv"},
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Read the motif instances the resource states, one row per protein and "
                "motif class, so a consumer can read which motifs a protein carries.",
                limitations=(
                    Limitation("A row states a position and references; the graph reads the protein and the class."),
                ),
            ),
            claims=(Claim("One row is one motif instance in one protein."),),
        ),
    )
