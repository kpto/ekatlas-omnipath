"""The lipids a structure database lists, with their cross-references."""

from pathlib import Path

from ekatlas import (
    Asset, AssetAuthority, AssetLayout, AssetOptions, AssetProfile, Claim,
    Limitation, Meaning, Purpose,
)

SOURCES = Path(__file__).parents[3] / "sources" / "lipidmaps"


class Lipidmaps(Asset):

    options = AssetOptions(
        name="lipidmaps",
        version="unversioned",
        profile=AssetProfile(
            subject="the lipids a structure database lists",
            coverage=(
                "one record per lipid, with its identifier and the ChEBI, PubChem and "
                "InChI key cross-references it states"
            ),
            authority=AssetAuthority.PRIMARY,
            basis=(
                "a lipid structure database shipped as one structure-data file inside "
                "an archive, one record per lipid"
            ),
        ),
        layout=AssetLayout(
            kind="sdf",
            locator=str(SOURCES),
            format="sdf",
            properties={"member": "structures.sdf"},
            members={"lipidmaps_rows": "lmsd__files"},
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Read the lipids the database lists, one record per lipid with the "
                "cross-references it states, so a consumer can resolve a lipid's "
                "identifiers onto each other.",
                limitations=(
                    Limitation(
                        "The database states a lipid's structure and chemistry; the "
                        "graph reads the identifiers and leaves the structure block."
                    ),
                    Limitation(
                        "A record that states no cross-reference contributes no link for "
                        "that system."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "One record is one lipid, with its identifier and the cross-"
                    "references it states."
                ),
            ),
        ),
    )
