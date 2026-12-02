"""The curated ligand-receptor pair asset in an R single-object file."""

from pathlib import Path

from ekatlas import (
    Asset,
    AssetAuthority,
    AssetLayout,
    AssetOptions,
    AssetProfile,
    Claim,
    Limitation,
    Meaning,
    Purpose,
)

SOURCES = Path(__file__).parents[3] / "sources" / "celltalkdb"


class CellTalkDb(Asset):

    options = AssetOptions(
        name="celltalkdb",
        version="unversioned",
        profile=AssetProfile(
            subject="curated ligand-receptor pairs",
            coverage=(
                "human ligand and receptor pairs with the gene symbols the resource "
                "states for both sides"
            ),
            authority=AssetAuthority.PRIMARY,
            basis=(
                "a curated resource shipped as one serialised R object holding a data "
                "frame, one row per ligand and receptor"
            ),
        ),
        layout=AssetLayout(
            kind="rdata",
            locator=str(SOURCES),
            format="rdata",
            members={"celltalk_pairs": "human__human_lr_pair.rds"},
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Read the ligand-receptor pairs a curated resource states, one row per "
                "ligand and receptor.",
                limitations=(
                    Limitation(
                        "The resource also states identifiers for both sides and a "
                        "reference; the graph reads the pair only."
                    ),
                    Limitation(
                        "A pair is the resource's own curation; it states no location, "
                        "cell type or effect."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "One row is one ligand and the receptor the resource pairs it with."
                ),
            ),
        ),
    )
