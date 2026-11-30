"""The curated ligand-receptor pair asset."""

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

SOURCES = Path(__file__).parents[3] / "sources" / "connectomedb2020"


class ConnectomeDb2020(Asset):

    options = AssetOptions(
        name="connectomedb2020",
        version="unversioned",
        profile=AssetProfile(
            subject="curated ligand-receptor pairs",
            coverage="human ligand-receptor pairs with the location of the ligand",
            authority=AssetAuthority.PRIMARY,
            basis="a curated cell-cell communication resource, one row per pair",
        ),
        layout=AssetLayout(
            kind="csv",
            locator=str(SOURCES),
            format="headered-text",
            properties={"delimiter": ",", "all_varchar": "true"},
            members={"ligand_receptor": "url__lsps.csv"},
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Read the ligand-receptor pairs a curated resource states, with the "
                "location it records for the ligand.",
                limitations=(
                    Limitation(
                        "The resource also states an accession and a reference for "
                        "each partner, written inside HTML markup; the graph does not "
                        "read those two columns, so a pair carries no reference here."
                    ),
                    Limitation(
                        "The rows name human genes only, and a pair states that the "
                        "resource records it, not that the pair signals in any cell or "
                        "tissue."
                    ),
                ),
            ),
            claims=(
                Claim("One row is one ligand and the receptor it is recorded with."),
            ),
        ),
    )
