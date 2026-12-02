"""The curated ligand-receptor asset of one cell-cell communication resource."""

from pathlib import Path

from ekatlas import (
    Asset, AssetAuthority, AssetLayout, AssetOptions, AssetProfile, Claim,
    Limitation, Meaning, Purpose,
)

SOURCES = Path(__file__).parents[3] / "sources" / "icellnet"


class Icellnet(Asset):

    options = AssetOptions(
        name="icellnet",
        version="unversioned",
        profile=AssetProfile(
            subject="curated ligand-receptor pairs for cell-cell communication",
            coverage=(
                "one row per ligand and receptor the resource states, each side up to "
                "several subunits, with the reference it cites"
            ),
            authority=AssetAuthority.PRIMARY,
            basis=(
                "a curated pairing of ligands and receptors, one row per pair with the "
                "subunit symbols in separate columns"
            ),
        ),
        layout=AssetLayout(
            kind="csv",
            locator=str(SOURCES),
            format="headered-text",
            properties={"delimiter": ";", "all_varchar": "true"},
            members={"icellnet_pairs": "url__ICELLNETdb.csv"},
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Read the ligand-receptor pairs the resource curates, with the subunit "
                "symbols it states for each side, so a consumer can follow a ligand to "
                "a receptor the resource places with it.",
                limitations=(
                    Limitation(
                        "The resource writes each side as up to several subunit columns; "
                        "the graph reads the columns as the members of that side."
                    ),
                    Limitation(
                        "The resource states a family and an alias for many pairs; the "
                        "graph reads the pair and the reference and not those."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "One row is one ligand-receptor pair the resource curates, with the "
                    "subunit symbols and the reference it states."
                ),
            ),
        ),
    )
