"""The curated signalling interaction asset."""

from pathlib import Path

from ekatlas import (
    Asset, AssetAuthority, AssetLayout, AssetOptions, AssetProfile, Claim,
    Limitation, Meaning, Purpose,
)

SOURCES = Path(__file__).parents[3] / "sources" / "signalink"


class Signalink(Asset):

    options = AssetOptions(
        name="signalink",
        version="unversioned",
        profile=AssetProfile(
            subject="curated signalling interactions between proteins",
            coverage="human protein pairs a curated signalling resource states, with the evidence it records",
            authority=AssetAuthority.PRIMARY,
            basis="a curated resource, one row per interaction with its evidence",
        ),
        layout=AssetLayout(
            kind="csv",
            locator=str(SOURCES),
            format="headered-text",
            properties={"delimiter": "\t"},
            members={"signalink_interactions": "edges__SLK3_layer0_2020_03_23.csv"},
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Read the protein pairs a curated signalling resource states, so the "
                "interaction layer can count a resource keyed by accession.",
                limitations=(
                    Limitation(
                        "A row states a pair and the evidence behind it; the graph reads "
                        "the pair, so the detection method and the publications are not "
                        "carried."
                    ),
                ),
            ),
            claims=(Claim("One row is one protein pair the resource states."),),
        ),
    )
