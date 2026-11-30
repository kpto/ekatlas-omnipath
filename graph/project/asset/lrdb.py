"""The curated ligand-receptor pair asset."""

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

SOURCES = Path(__file__).parents[3] / "sources" / "lrdb"


class Lrdb(Asset):

    options = AssetOptions(
        name="lrdb",
        version="unversioned",
        profile=AssetProfile(
            subject="curated ligand-receptor pairs",
            coverage="human ligand and receptor pairs a curated resource states, with the references behind each",
            authority=AssetAuthority.PRIMARY,
            basis="a curated resource, one row per ligand and receptor",
        ),
        layout=AssetLayout(
            kind="csv",
            locator=str(SOURCES),
            format="headered-text",
            properties={"delimiter": "\t"},
            members={"lrdb_pairs": "url__LRdb_122019.txt"},
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Read the ligand-receptor pairs a curated resource states, one row per "
                "ligand and receptor.",
                limitations=(
                    Limitation(
                        "A row states a pair and the references behind it; the graph "
                        "reads the pair, so the references are not carried."
                    ),
                ),
            ),
            claims=(Claim("One row is one ligand and the receptor the resource pairs it with."),),
        ),
    )
