"""The curated ligand-receptor workbook asset."""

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

SOURCES = Path(__file__).parents[3] / "sources" / "embrace"


class Embrace(Asset):

    options = AssetOptions(
        name="embrace",
        version="unversioned",
        profile=AssetProfile(
            subject="curated ligand-receptor pairs",
            coverage=(
                "mouse ligand-receptor pairs a curated resource states, with the "
                "expression it records for each side"
            ),
            authority=AssetAuthority.PRIMARY,
            basis="a curated workbook, one row per ligand and receptor",
        ),
        layout=AssetLayout(
            kind="xlsx",
            locator=str(SOURCES),
            format="xlsx",
            members={"ligand_receptor_pairs": "url_rescued__mmc2_embrace.xlsx"},
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Read the ligand-receptor pairs a curated workbook states, one row per "
                "ligand and receptor.",
                limitations=(
                    Limitation(
                        "The workbook states mouse gene symbols and the expression "
                        "counts behind each side; the graph reads the pair only, so a "
                        "pair is keyed by the symbols as written and not resolved onto "
                        "another system."
                    ),
                    Limitation(
                        "A pair is the resource's own curation; it states no location, "
                        "no effect and no cell type."
                    ),
                ),
            ),
            claims=(
                Claim("One row is one ligand and the receptor the resource pairs it with."),
            ),
        ),
    )
