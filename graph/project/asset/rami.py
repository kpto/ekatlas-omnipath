"""The ligand-receptor pairs a cell-communication resource states."""

from pathlib import Path

from ekatlas import (
    Asset, AssetAuthority, AssetLayout, AssetOptions, AssetProfile, Claim,
    Limitation, Meaning, Purpose,
)

SOURCES = Path(__file__).parents[3] / "sources" / "rami"


class Rami(Asset):

    options = AssetOptions(
        name="rami",
        version="unversioned",
        profile=AssetProfile(
            subject="the ligand-receptor pairs a cell-communication resource states",
            coverage=(
                "one row per ligand and receptor pair, with each partner's approved "
                "symbol and the databases that state it"
            ),
            authority=AssetAuthority.DERIVED,
            basis=(
                "a cell-communication resource shipped as a delimited pair table, one "
                "row per ligand and receptor pair"
            ),
        ),
        layout=AssetLayout(
            kind="csv",
            locator=str(SOURCES),
            format="headered-text",
            properties={
                "delimiter": "\t",
                "where": (
                    "ligand_approvedsymbol <> '' AND receptor_approvedsymbol <> ''"
                ),
            },
            members={"rami_pairs": "fantom_url__PairsLigRec.txt"},
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Read the ligand-receptor pairs the resource states, one row per pair "
                "with each partner's approved symbol, so a consumer can follow a ligand "
                "to the receptors a resource pairs it with.",
                limitations=(
                    Limitation(
                        "The resource aggregates several databases; the graph reads the "
                        "pair and leaves the per-database evidence columns."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "One row is one ligand and receptor pair, with each partner's "
                    "approved symbol."
                ),
            ),
        ),
    )
