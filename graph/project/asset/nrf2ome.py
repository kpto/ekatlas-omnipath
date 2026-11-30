"""The curated protein pair asset with its own flags."""

from pathlib import Path

from ekatlas import (
    Asset, AssetAuthority, AssetLayout, AssetOptions, AssetProfile, Claim,
    Limitation, Meaning, Purpose,
)

SOURCES = Path(__file__).parents[3] / "sources" / "nrf2ome"


class Nrf2ome(Asset):

    options = AssetOptions(
        name="nrf2ome",
        version="unversioned",
        profile=AssetProfile(
            subject="protein pairs from a curated network",
            coverage="human protein pairs a curated network states, with two flags and a reference per pair",
            authority=AssetAuthority.PRIMARY,
            basis="a curated network, one row per protein pair",
        ),
        layout=AssetLayout(
            kind="csv",
            locator=str(SOURCES),
            format="headered-text",
            properties={"delimiter": ",", "header": "false"},
            members={"protein_pairs": "url__nrf2ome.csv"},
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Read the protein pairs a curated network states, one row per pair, so "
                "the interaction layer can count another source.",
                limitations=(
                    Limitation(
                        "The file states two numeric flags and a sign per pair and no "
                        "header; the graph reads the pair and the reference and does not "
                        "interpret the flags."
                    ),
                    Limitation(
                        "A pair is the network's own curation; it states no method and no "
                        "direction."
                    ),
                ),
            ),
            claims=(Claim("One row is one protein pair the network states."),),
        ),
    )
