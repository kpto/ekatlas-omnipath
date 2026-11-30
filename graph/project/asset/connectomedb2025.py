"""curated ligand-receptor pairs, later release."""

from pathlib import Path

from ekatlas import (
    Asset, AssetAuthority, AssetLayout, AssetOptions, AssetProfile, Claim,
    Limitation, Meaning, Purpose,
)

SOURCES = Path(__file__).parents[3] / "sources" / "connectomedb2025"


class ConnectomeDb2025(Asset):

    options = AssetOptions(
        name="connectomedb2025",
        version="unversioned",
        profile=AssetProfile(
            subject="curated ligand-receptor pairs, later release",
            coverage="human ligand and receptor pairs a curated resource states, with the evidence it records",
            authority=AssetAuthority.PRIMARY,
            basis="a curated resource, one row per ligand and receptor",
        ),
        layout=AssetLayout(
            kind="csv",
            locator=str(SOURCES),
            format="headered-text",
            properties={"delimiter": "\t"} if "url__ConnectomeDB2025_human.csv".endswith(".txt") else {"delimiter": ","},
            members={"connectomedb2025_pairs": "url__ConnectomeDB2025_human.csv"},
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Read the ligand-receptor pairs a later release states, one row per ligand and receptor.",
                limitations=(
                    Limitation("A row states a pair and the evidence behind it; the graph reads the pair, so the evidence is not carried."),
                    Limitation("The resource is a later release than the one the graph already reads, so the same pair may be stated by both releases."),
                ),
            ),
            claims=(Claim("One row is one ligand and the receptor the resource pairs it with."),),
        ),
    )
