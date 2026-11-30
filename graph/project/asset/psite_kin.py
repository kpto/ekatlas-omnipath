"""The curated kinase-substrate asset: enzymes and the residues they modify."""

from pathlib import Path

from ekatlas import (
    Asset,
    AssetAuthority,
    AssetLayout,
    AssetOptions,
    AssetProfile,
    Limitation,
    Meaning,
    Purpose,
)

SOURCES = Path(__file__).parents[3] / "sources" / "psite_kin"


class PsiteKinaseSubstrates(Asset):

    options = AssetOptions(
        name="psite_kin",
        version="unversioned",
        profile=AssetProfile(
            subject="enzyme to substrate modifications",
            coverage=(
                "curated kinase-substrate pairs with the modified residue, across "
                "several organisms"
            ),
            authority=AssetAuthority.PRIMARY,
            basis=(
                "a curated modification resource, one row per kinase, substrate and "
                "modified residue"
            ),
        ),
        layout=AssetLayout(
            kind="csv",
            locator=str(SOURCES),
            format="headered-text",
            properties={"delimiter": "\t", "skip": "3"},
            members={"kinase_substrates": "url__Kinase_Substrate_Dataset.gz"},
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Read the kinase-substrate modifications a curated resource states, "
                "with the residue each one modifies.",
                limitations=(
                    Limitation(
                        "The rows carry no literature reference of their own, so a "
                        "consumer cannot check the evidence behind a modification."
                    ),
                    Limitation(
                        "The rows mix organisms, and a pair stated in mouse or rat is "
                        "not stated for human."
                    ),
                ),
            ),
        ),
    )
