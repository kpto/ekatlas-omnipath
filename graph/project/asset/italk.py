"""The curated ligand-receptor pair asset in an R workspace file."""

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

SOURCES = Path(__file__).parents[3] / "sources" / "italk"


class Italk(Asset):

    options = AssetOptions(
        name="italk",
        version="unversioned",
        profile=AssetProfile(
            subject="curated ligand-receptor pairs",
            coverage=(
                "human ligand and receptor pairs with the approved symbols the "
                "resource states for both sides and its classification"
            ),
            authority=AssetAuthority.PRIMARY,
            basis=(
                "a curated resource shipped as a serialised R workspace holding one "
                "data frame, one row per ligand and receptor"
            ),
        ),
        layout=AssetLayout(
            kind="rdata",
            locator=str(SOURCES),
            format="rdata",
            members={"italk_pairs": "url__LR_database.rda"},
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Read the ligand-receptor pairs a curated resource states, one row per "
                "ligand and receptor.",
                limitations=(
                    Limitation(
                        "The resource also states a pair token, names for both sides "
                        "and a classification; the graph reads the pair only."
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
