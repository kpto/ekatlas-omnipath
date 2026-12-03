"""The protein-metabolite interactions a proteomics resource states."""

from pathlib import Path

from ekatlas import (
    Asset, AssetAuthority, AssetLayout, AssetOptions, AssetProfile, Claim,
    Limitation, Meaning, Purpose,
)

SOURCES = Path(__file__).parents[3] / "sources" / "pmidb"


class Pmidb(Asset):

    options = AssetOptions(
        name="pmidb",
        version="unversioned",
        profile=AssetProfile(
            subject="the protein-metabolite interactions a proteomics resource states",
            coverage=(
                "one row per tested protein and metabolite pair the resource calls an "
                "interaction, with the technology, the sample source and the reference"
            ),
            authority=AssetAuthority.PRIMARY,
            basis=(
                "a proteomics resource shipped as a delimited interaction table, one "
                "row per tested pair with a stated verdict"
            ),
        ),
        layout=AssetLayout(
            kind="csv",
            locator=str(SOURCES),
            format="headered-text",
            properties={
                "delimiter": "\t",
                # The file states a verdict for every tested pair; the graph reads
                # the pairs the resource calls an interaction and leaves the rest.
                "where": "interaction = 'TRUE'",
            },
            members={"pmidb_interactions": "download__interaction.txt"},
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Read the protein-metabolite pairs the resource calls interactions, "
                "one row per pair with the technology and the reference, so a consumer "
                "can follow which protein a resource records a metabolite binding.",
                limitations=(
                    Limitation(
                        "The file also states the pairs the resource tested and did not "
                        "call an interaction; the graph reads the pairs it calls and "
                        "leaves the rest."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "One row is one tested protein and metabolite pair with the "
                    "resource's verdict, the technology and the reference."
                ),
            ),
        ),
    )
