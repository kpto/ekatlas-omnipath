"""The interaction edges of a curated cell map, as the file states them."""

from pathlib import Path

from ekatlas import (
    Asset, AssetAuthority, AssetLayout, AssetOptions, AssetProfile, Claim,
    Limitation, Meaning, Purpose,
)

SOURCES = Path(__file__).parents[3] / "sources" / "ccmap"


class CcmapEdges(Asset):

    options = AssetOptions(
        name="ccmap_edges",
        version="unversioned",
        profile=AssetProfile(
            subject="the interaction edges a curated cell map states over human proteins",
            coverage=(
                "one row per edge of the map, with the two proteins' symbols, the "
                "kind of relation, the identifier the map gives each endpoint and the "
                "publication behind it"
            ),
            authority=AssetAuthority.PRIMARY,
            basis=(
                "a curated cell map shipped as an edge table and a node table; the "
                "graph reads the edge table, one row per edge"
            ),
        ),
        layout=AssetLayout(
            kind="csv",
            locator=str(SOURCES),
            format="headered-text",
            properties={
                "delimiter": "\t",
                "member": "cell-map-edge-attributes.txt",
                # The map states several kinds of relation over the same pairwise
                # shape; the graph's interaction layer reads the binding kind, and a
                # partner the map leaves unspecified is not a molecule.
                "where": (
                    "interaction_type = 'INTERACTS_WITH' "
                    "AND gene_symbol_a <> 'NOT_SPECIFIED' "
                    "AND gene_symbol_b <> 'NOT_SPECIFIED'"
                ),
            },
            members={
                "ccmap_edge_rows": "edges__cell-map-edge-attributes.txt.zip"
            },
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Read the binding edges the map states, one row per edge with the two "
                "proteins' symbols and the publication behind it, so a consumer can "
                "follow what the map records as bound.",
                limitations=(
                    Limitation(
                        "The map stores the two endpoints by their own record "
                        "identifier as well as by symbol; the graph reads the symbols "
                        "the edge itself states."
                    ),
                    Limitation(
                        "The map states other kinds of relation (co-membership, state "
                        "change, reaction); the graph reads the binding kind and leaves "
                        "the rest."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "One row is one edge of the map, with the two symbols, the kind, "
                    "the endpoints' identifiers and the publication it states."
                ),
            ),
        ),
    )
