"""The curated intercellular role asset."""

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

SOURCES = Path(__file__).parents[3] / "sources" / "cellphonedb"


class CellPhoneDb(Asset):

    options = AssetOptions(
        name="cellphonedb",
        version="unversioned",
        profile=AssetProfile(
            subject="roles molecules play across cells",
            coverage=(
                "human molecules with a flag for each role a cell-cell "
                "communication resource records them in"
            ),
            authority=AssetAuthority.DERIVED,
            basis=(
                "a communication resource that annotates each molecule with role "
                "flags, one row per molecule"
            ),
        ),
        layout=AssetLayout(
            kind="csv",
            locator=str(SOURCES),
            format="headered-text",
            properties={"delimiter": ","},
            members={"proteins": "protein_input.csv__protein_input.csv"},
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Read the roles a communication resource records for a molecule, one "
                "flag per role.",
                limitations=(
                    Limitation(
                        "The source states its remaining role columns - peripheral, "
                        "integrin, biosynthetic pathway and free-text tags - which the "
                        "graph does not read yet, so a role those columns state is "
                        "absent here."
                    ),
                    Limitation(
                        "A role is the resource's own flag for a molecule, not a "
                        "measured location and not a statement about a cell type."
                    ),
                ),
            ),
            claims=(
                Claim("One row is one molecule and the roles the source flags for it."),
            ),
        ),
    )
