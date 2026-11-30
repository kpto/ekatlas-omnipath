"""The curated signalling network asset."""

from pathlib import Path

from ekatlas import (
    Asset, AssetAuthority, AssetLayout, AssetOptions, AssetProfile, Claim,
    Limitation, Meaning, Purpose,
)

SOURCES = Path(__file__).parents[3] / "sources" / "hsn"


class Hsn(Asset):

    options = AssetOptions(
        name="hsn",
        version="unversioned",
        profile=AssetProfile(
            subject="directed signalling relations between genes",
            coverage="human gene pairs a curated network states, with the effect sign and both identifiers",
            authority=AssetAuthority.DERIVED,
            basis="a curated signalling network, one row per gene pair and sign",
        ),
        layout=AssetLayout(
            kind="csv",
            locator=str(SOURCES),
            format="headered-text",
            properties={"delimiter": ",", "header": "false", "skip": "1"},
            members={"signalling": "rescued__WangLab_HumanSignalingNet_v6.csv"},
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Read the directed signalling relations a curated network states, one row per gene pair and sign.",
                limitations=(
                    Limitation(
                        "A row states a pair, a sign and both identifiers; it gives no reference and no method."
                    ),
                    Limitation(
                        "The network is a static release, and a pair it does not state is not evidence of absence."
                    ),
                ),
            ),
            claims=(Claim("One row is one directed gene pair and its sign."),),
        ),
    )
