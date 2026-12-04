"""The chemical-protein interactions a pharmacology resource states."""

from pathlib import Path

from ekatlas import (
    Asset, AssetAuthority, AssetLayout, AssetOptions, AssetProfile, Claim,
    Limitation, Meaning, Purpose,
)

SOURCES = Path(__file__).parents[3] / "sources" / "stitch"


class Stitch(Asset):

    options = AssetOptions(
        name="stitch",
        version="5.0",
        profile=AssetProfile(
            subject="the chemical-protein interactions a pharmacology resource states",
            coverage=(
                "one row per recorded protein and chemical pair the resource calls a "
                "binding, with the action and the confidence it states"
            ),
            authority=AssetAuthority.DERIVED,
            basis=(
                "a pharmacology resource shipped as one delimited action table per "
                "organism, one row per protein and chemical action"
            ),
        ),
        layout=AssetLayout(
            kind="csv",
            locator=str(SOURCES),
            format="headered-text",
            properties={
                "delimiter": "\t",
                # The file states each pair in both orders and in several modes; the
                # graph reads the human binding rows with the protein stated first.
                "where": (
                    "item_id_a LIKE '9606.ENSP%' "
                    "AND item_id_b LIKE 'CIDm%' "
                    "AND mode = 'binding'"
                ),
            },
            members={
                "stitch_actions": "download__9606.actions.v5.0.tsv.gz"
            },
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Read the protein and chemical pairs the resource calls a binding, "
                "one row per pair, so a consumer can follow a protein to the chemicals "
                "a resource records it binding.",
                limitations=(
                    Limitation(
                        "The resource states each pair once per mode and in both "
                        "orders; the graph reads the human binding rows and leaves the "
                        "predicted and non-binding modes and the mouse file."
                    ),
                    Limitation(
                        "The resource states each side in its own identifier system; "
                        "the protein resolves to a gene symbol through the authority's "
                        "identifier table."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "One row is one protein and chemical pair the resource calls a "
                    "binding, with the action and confidence it states."
                ),
            ),
        ),
    )
