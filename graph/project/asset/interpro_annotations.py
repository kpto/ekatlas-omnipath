"""The protein family annotation asset."""

from pathlib import Path

from ekatlas import (
    Asset, AssetAuthority, AssetLayout, AssetOptions, AssetProfile, Claim,
    Limitation, Meaning, Purpose,
)

SOURCES = Path(__file__).parents[3] / "sources" / "interpro"


class InterproAnnotations(Asset):

    options = AssetOptions(
        name="interpro_annotations",
        version="unversioned",
        profile=AssetProfile(
            subject="protein regions and the family entries they belong to",
            coverage="human protein accessions, the entry each region belongs to, and the region's bounds",
            authority=AssetAuthority.DERIVED,
            basis="a cross-reference table, one row per protein region and entry",
        ),
        layout=AssetLayout(
            kind="csv",
            locator=str(SOURCES),
            format="headered-text",
            properties={
                "delimiter": "\t",
                # The table covers several organisms; the graph reads the human rows.
                "where": "organism = '9606'",
            },
            members={"interpro_annotations": "annot_rescued__interpro-_u.tsv"},
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Read the family entries a human protein's regions belong to, one row per "
                "region and entry, so a consumer can read a protein's parts.",
                limitations=(
                    Limitation(
                        "A row states a region's bounds and the entry it belongs to; the "
                        "graph reads the pair, not the bounds."
                    ),
                ),
            ),
            claims=(Claim("One row is one protein region and the entry it belongs to."),),
        ),
    )
