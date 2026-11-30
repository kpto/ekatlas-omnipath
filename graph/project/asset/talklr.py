"""The curated talklr ligand-receptor asset, in the R data format."""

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

SOURCES = Path(__file__).parents[3] / "sources" / "talklr"


class Talklr(Asset):

    options = AssetOptions(
        name="talklr",
        version="unversioned",
        profile=AssetProfile(
            subject="curated ligand-receptor pairs",
            coverage="human ligand-receptor pairs with the resource's own support columns",
            authority=AssetAuthority.PRIMARY,
            basis="a curated resource, one row per ligand and receptor",
        ),
        layout=AssetLayout(
            kind="rdata",
            locator=str(SOURCES),
            format="rdata",
            members={"talklr_pairs": "url__receptor_ligand.rda"},
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Read the ligand-receptor pairs a curated resource states, one row per "
                "ligand and receptor.",
                limitations=(
                    Limitation(
                        "The resource states support columns and a reference; the graph "
                        "reads the pair only, so a pair carries neither its evidence nor "
                        "its reference."
                    ),
                    Limitation(
                        "A pair is the resource's own curation; it states no location "
                        "and no cell type."
                    ),
                ),
            ),
            claims=(
                Claim("One row is one ligand and the receptor the resource pairs it with."),
            ),
        ),
    )
