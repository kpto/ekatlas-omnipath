"""curated ligand-receptor pairs with downstream factors."""

from pathlib import Path

from ekatlas import (
    Asset, AssetAuthority, AssetLayout, AssetOptions, AssetProfile, Claim,
    Limitation, Meaning, Purpose,
)

SOURCES = Path(__file__).parents[3] / "sources" / "cellcall"


class Cellcall(Asset):

    options = AssetOptions(
        name="cellcall",
        version="unversioned",
        profile=AssetProfile(
            subject="curated ligand-receptor pairs with downstream factors",
            coverage="human ligand, receptor and transcription factor triples a curated resource states",
            authority=AssetAuthority.PRIMARY,
            basis="a curated resource, one row per ligand, receptor and factor",
        ),
        layout=AssetLayout(
            kind="csv",
            locator=str(SOURCES),
            format="headered-text",
            properties={"delimiter": "\t"} if "db__new_ligand_receptor_TFs.txt".endswith(".txt") else {"delimiter": ","},
            members={"cellcall_pairs": "db__new_ligand_receptor_TFs.txt"},
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Read the ligand-receptor pairs a curated resource states, one row per ligand and receptor.",
                limitations=(
                    Limitation("A row states a pair and the factor and pathway it records; the graph reads the pair, so the factor and the pathway are not carried."),
                    Limitation("The resource is a static release, and a pair it does not state is not evidence of absence."),
                ),
            ),
            claims=(Claim("One row is one ligand and the receptor the resource pairs it with."),),
        ),
    )
