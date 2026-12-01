"""The curated cell-cell interaction protein-role asset."""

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

SOURCES = Path(__file__).parents[3] / "sources" / "cellcellinteractions"


class CellCellInteractions(Asset):

    options = AssetOptions(
        name="cellcellinteractions",
        version="unversioned",
        profile=AssetProfile(
            subject="proteins that take part in cell-cell interactions and the role each plays",
            coverage=(
                "the resource's proteins whose name is a gene symbol, with the role "
                "flag it states for each"
            ),
            authority=AssetAuthority.PRIMARY,
            basis=(
                "a curated list, one row per protein and the role flag the resource "
                "states for it"
            ),
        ),
        layout=AssetLayout(
            kind="csv",
            locator=str(SOURCES),
            format="headered-text",
            properties={
                "delimiter": "\t",
                "where": "regexp_matches(\"hgnc_symbol\", '^[A-Za-z0-9.-]+$')",
            },
            members={"cellcell_proteins": "url__CellCellInteractions"},
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Read the proteins the resource places in a cell-cell interaction and "
                "the role flag it states for each, so a consumer can read the part a molecule "
                "plays across cells.",
                limitations=(
                    Limitation(
                        "Six rows state a description, a mouse gene name or a list of "
                        "names rather than one gene symbol; the graph does not read "
                        "them."
                    ),
                    Limitation(
                        "The file states one composite flag, such as "
                        "'ECM/Receptor/Ligand'; the graph reads its ECM, ligand and "
                        "receptor parts."
                    ),
                ),
            ),
            claims=(
                Claim("One row is one protein and the role flag the resource states."),
            ),
        ),
    )
