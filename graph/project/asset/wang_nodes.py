"""The network's node table: the molecules it names and the numbers it gives them."""

from pathlib import Path

from ekatlas import (
    Asset, AssetAuthority, AssetLayout, AssetOptions, AssetProfile, Claim,
    Limitation, Meaning, Purpose,
)

SOURCES = Path(__file__).parents[3] / "sources" / "wang"


class WangNodes(Asset):

    options = AssetOptions(
        name="wang_nodes",
        version="6",
        profile=AssetProfile(
            subject="the molecules a signalling network names and the node numbers it gives them",
            coverage=(
                "one row per node of the network, with its gene name, its Entrez "
                "identifier and the function and location it states"
            ),
            authority=AssetAuthority.PRIMARY,
            basis=(
                "a curated human signalling network shipped as one file whose first "
                "section lists the network's nodes and whose second lists its links"
            ),
        ),
        layout=AssetLayout(
            kind="csv",
            locator=str(SOURCES),
            format="headered-text",
            properties={
                "delimiter": ",",
                # The file opens with a prose preamble and a notes block; the node
                # table's own header sits on the file's forty-third line.
                "skip": "42",
                "all_varchar": "true",
                # The file states a second, differently shaped table after this
                # one; a node row always fills the function column and the trailing
                # table's rows do not, so the read keeps the node table.
                "where": (
                    "molecular_function IS NOT NULL AND molecular_function <> ''"
                ),
                "null_padding": "true",
            },
            members={
                "wang_node_rows": (
                    "rescued__WangLab_HumanSignalingNetwork_v6-format2.csv"
                )
            },
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Read the network's nodes, one row per molecule with the number the "
                "network gives it, so a consumer can follow a link's endpoints to the "
                "molecules they are.",
                limitations=(
                    Limitation(
                        "The node number is the network's own handle, not a "
                        "cross-reference; the graph reads it only to resolve the "
                        "network's links."
                    ),
                    Limitation(
                        "The function and location the file states are free text the "
                        "network assigns; the graph reads the gene name and leaves "
                        "both."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "One row is one node of the network, with the number, gene name "
                    "and Entrez identifier the file states."
                ),
            ),
        ),
    )
