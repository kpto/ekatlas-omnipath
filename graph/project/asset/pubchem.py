"""The preferred-identifier map of a chemical database."""

from pathlib import Path

from ekatlas import (
    Asset, AssetAuthority, AssetLayout, AssetOptions, AssetProfile, Claim,
    Limitation, Meaning, Purpose,
)

SOURCES = Path(__file__).parents[3] / "sources" / "pubchem"


class Pubchem(Asset):

    options = AssetOptions(
        name="pubchem",
        version="unversioned",
        profile=AssetProfile(
            subject="the preferred-identifier map of a chemical database",
            coverage=(
                "one row per recorded identifier and the preferred identifier it "
                "resolves to, from the database's preferred-identifier file"
            ),
            authority=AssetAuthority.PRIMARY,
            basis=(
                "a chemical database shipped as its preferred-identifier map, one row "
                "per identifier with no header line"
            ),
        ),
        layout=AssetLayout(
            kind="csv",
            locator=str(SOURCES),
            format="headered-text",
            properties={
                "delimiter": "\t",
                "header": "false",
                "all_varchar": "true",
            },
            members={"pubchem_preferred_rows": "CID-Preferred__CID-Preferred.gz"},
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Read the preferred-identifier map the database states, one row per "
                "identifier and the preferred identifier it resolves to, so a consumer "
                "can resolve a recorded identifier onto the database's preferred one.",
                limitations=(
                    Limitation(
                        "The database publishes several maps; the graph reads the "
                        "preferred-identifier map and leaves the component, parent and "
                        "InChI-key maps."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "One row is one identifier and the preferred identifier the database "
                    "resolves it to."
                ),
            ),
        ),
    )
