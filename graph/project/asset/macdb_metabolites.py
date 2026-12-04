"""The metabolite groups a metabolomics resource states for compounds."""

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

SOURCES = Path(__file__).parents[3] / "sources" / "macdb"


class Macdb(Asset):

    options = AssetOptions(
        name="macdb_metabolites",
        version="unversioned",
        profile=AssetProfile(
            subject="the groups a metabolomics resource states for compounds",
            coverage=(
                "one row per compound row, with the compound's name, its PubChem "
                "identifier and the group the resource places it in"
            ),
            authority=AssetAuthority.PRIMARY,
            basis=(
                "a metabolomics resource's compound download, one row per compound, "
                "shipped after a differently shaped trait table"
            ),
        ),
        layout=AssetLayout(
            kind="csv",
            locator=str(SOURCES),
            format="macdb",
            members={"macdb_metabolites": "download__get_download_file"},
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Read the compounds a metabolomics resource names and the group it "
                "places each in, one row per compound row, so a consumer can follow a "
                "compound to the group the resource states.",
                limitations=(
                    Limitation(
                        "The download also states a run of measurement columns per row "
                        "that it does not label; the graph reads the name, the compound "
                        "identifier and the group and not the measurements."
                    ),
                    Limitation(
                        "The download begins with a differently shaped trait table; the "
                        "graph reads the compound rows and not the trait table."
                    ),
                    Limitation(
                        "A compound may appear in several rows with different names and "
                        "groups; the graph reads the row and keeps the repeats."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "One row is one compound row, with its name, its PubChem "
                    "identifier and the group the resource states."
                ),
            ),
        ),
    )
