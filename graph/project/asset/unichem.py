"""The chemical cross-references a compound-identifier hub states."""

from pathlib import Path

from ekatlas import (
    Asset, AssetAuthority, AssetLayout, AssetOptions, AssetProfile, Claim,
    Limitation, Meaning, Purpose,
)

SOURCES = Path(__file__).parents[3] / "sources" / "unichem"


class Unichem(Asset):

    options = AssetOptions(
        name="unichem",
        version="unversioned",
        profile=AssetProfile(
            subject="the chemical cross-references a compound-identifier hub states",
            coverage=(
                "one row per identifier pair the hub states between two of its "
                "source databases"
            ),
            authority=AssetAuthority.DERIVED,
            basis=(
                "a compound-identifier hub shipped as one delimited cross-reference "
                "file per pair of source databases, one row per identifier pair"
            ),
        ),
        layout=AssetLayout(
            kind="csv",
            locator=str(SOURCES),
            format="headered-text",
            properties={
                "delimiter": "\t",
                # The file states its two systems in a descriptive header line and
                # then one pair per row; the fields are fixed by their position.
                "header": "false",
                "skip": "1",
                "all_varchar": "true",
            },
            members={
                "unichem_cross_references": (
                    "src1src22_chembl_pubchem__src1src22.txt.gz"
                )
            },
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Read the identifier pairs the hub states, one row per pair, so a "
                "consumer can resolve a compound's identifier in one database onto "
                "the identifier the hub states for another.",
                limitations=(
                    Limitation(
                        "The hub ships one file per pair of source databases; the "
                        "graph reads the ChEMBL-PubChem file and leaves the other "
                        "pairs."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "One row is one identifier pair the hub states between its ChEMBL "
                    "and PubChem sources."
                ),
            ),
        ),
    )
