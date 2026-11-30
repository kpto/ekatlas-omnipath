"""The function annotation asset."""

from pathlib import Path

from ekatlas import (
    Asset, AssetAuthority, AssetLayout, AssetOptions, AssetProfile, Claim,
    Limitation, Meaning, Purpose,
)

SOURCES = Path(__file__).parents[3] / "sources" / "goa"


class Goa(Asset):

    options = AssetOptions(
        name="goa",
        version="unversioned",
        profile=AssetProfile(
            subject="protein function annotations",
            coverage=(
                "human proteins and the functions, processes and components the "
                "consortium associates with them, with the evidence it records"
            ),
            authority=AssetAuthority.DERIVED,
            basis="a consortium's annotation file, one row per protein and term",
        ),
        layout=AssetLayout(
            kind="csv",
            locator=str(SOURCES),
            format="headered-text",
            properties={
                "delimiter": "\t",
                "header": "false",
                # The file opens with comment lines and states a qualifier per row;
                # the graph reads the protein rows the curators did not negate.
                "where": (
                    "db NOT LIKE '!%' AND object_type = 'protein' AND "
                    "qualifier NOT LIKE 'NOT%'"
                ),
            },
            members={"goa_annotations": "human__goa_human.gaf.gz"},
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Read the function annotations a consortium publishes for human "
                "proteins, one row per protein and term, so a consumer can read what a "
                "protein is known to do.",
                limitations=(
                    Limitation(
                        "A row is a curator's inference from the evidence it cites; it "
                        "states no measurement and no condition."
                    ),
                    Limitation(
                        "The graph reads the positive associations and the accession, "
                        "term and aspect; the evidence, the reference and the qualifier "
                        "are not carried."
                    ),
                ),
            ),
            claims=(Claim("One row is one protein, term and evidence the consortium states."),),
        ),
    )
