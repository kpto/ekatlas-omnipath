"""The ligand-target interactions a pharmacology guide states."""

from pathlib import Path

from ekatlas import (
    Asset, AssetAuthority, AssetLayout, AssetOptions, AssetProfile, Claim,
    Limitation, Meaning, Purpose,
)

SOURCES = Path(__file__).parents[3] / "sources" / "guidetopharma"


class Guidetopharma(Asset):

    options = AssetOptions(
        name="guidetopharma",
        version="2026_3_1",
        profile=AssetProfile(
            subject="the ligand-target interactions a pharmacology guide states",
            coverage=(
                "one row per associated ligand and target, with the target's gene "
                "symbol and accession, the ligand, the action and the affinity"
            ),
            authority=AssetAuthority.PRIMARY,
            basis=(
                "a curated pharmacology guide shipped as a delimited interaction "
                "table, one row per associated pair"
            ),
        ),
        layout=AssetLayout(
            kind="csv",
            locator=str(SOURCES),
            format="headered-text",
            properties={
                "delimiter": ",",
                # The file opens with a commented version line before its header.
                "skip": "1",
            },
            members={
                "guidetopharma_interaction_rows": "interactions.csv__interactions.csv"
            },
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Read the ligand-target interactions the guide states, one row per pair "
                "with the target's gene symbol, the ligand and the action, so a consumer "
                "can follow which ligands a guide associates with a target.",
                limitations=(
                    Limitation(
                        "The guide states a ligand, often a small molecule, against a "
                        "protein target; the graph reads the target's gene symbol and "
                        "carries the ligand as stated."
                    ),
                    Limitation(
                        "The graph reads the action and the affinity summary and leaves "
                        "the assay and cross-reference columns."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "One row is one associated ligand and target, with the target's gene "
                    "symbol, the ligand, the action and the affinity."
                ),
            ),
        ),
    )
