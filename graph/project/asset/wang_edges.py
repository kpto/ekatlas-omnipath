"""The network's link table: the directed links it states between its nodes."""

from pathlib import Path

from ekatlas import (
    Asset, AssetAuthority, AssetLayout, AssetOptions, AssetProfile, Claim,
    Limitation, Meaning, Purpose,
)

SOURCES = Path(__file__).parents[3] / "sources" / "wang"


class WangEdges(Asset):

    options = AssetOptions(
        name="wang_edges",
        version="6",
        profile=AssetProfile(
            subject="the directed links a signalling network states between its nodes",
            coverage=(
                "one row per link of the network, with the two node numbers it joins "
                "and the sign it states"
            ),
            authority=AssetAuthority.PRIMARY,
            basis=(
                "a curated human signalling network shipped as one file whose second "
                "section lists the network's directed links by node number and sign"
            ),
        ),
        layout=AssetLayout(
            kind="csv",
            locator=str(SOURCES),
            format="headered-text",
            properties={
                "delimiter": ",",
                # The link table's own header sits on the file's six thousand six
                # hundred and thirty-fifth line, after the node table.
                "skip": "6634",
                "all_varchar": "true",
                "null_padding": "true",
            },
            members={
                "wang_edge_rows": (
                    "rescued__WangLab_HumanSignalingNetwork_v6-format2.csv"
                )
            },
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Read the network's directed links, one row per link with the two node "
                "numbers it joins and the sign it states, so a consumer can follow "
                "what the network says acts on what.",
                limitations=(
                    Limitation(
                        "A link joins two of the network's node numbers, not two "
                        "identifiers; the graph resolves each number against the "
                        "network's node table."
                    ),
                    Limitation(
                        "The sign is the network's own marker; the graph reads it as "
                        "the direction the link states."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "One row is one directed link of the network, with the two node "
                    "numbers and the sign the file states."
                ),
            ),
        ),
    )
