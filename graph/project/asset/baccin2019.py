"""The ligand-receptor pairs a bone-marrow cell-atlas resource states."""

from pathlib import Path

from ekatlas import (
    Asset, AssetAuthority, AssetLayout, AssetOptions, AssetProfile, Claim,
    Limitation, Meaning, Purpose,
)

SOURCES = Path(__file__).parents[3] / "sources" / "baccin2019"


class Baccin2019(Asset):

    options = AssetOptions(
        name="baccin2019",
        version="unversioned",
        profile=AssetProfile(
            subject="the ligand-receptor pairs a bone-marrow cell-atlas resource states",
            coverage=(
                "one row per ligand and receptor pair, with each partner's mouse "
                "symbol and the resource that carried the pair"
            ),
            authority=AssetAuthority.DERIVED,
            basis=(
                "a published cell-atlas supplement workbook, one sheet holding the "
                "ligand-receptor pairs below a title row"
            ),
        ),
        layout=AssetLayout(
            kind="xlsx",
            locator=str(SOURCES),
            format="xlsx",
            # The workbook holds many sheets of gene sets; the ligand-receptor
            # table is one of them, and its header sits below a title row.
            properties={
                "sheet": "xl/worksheets/sheet37.xml",
                "skip": "1",
            },
            members={
                "baccin_pairs": "url__41556_2019_439_MOESM3_ESM.xlsx"
            },
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Read the ligand-receptor pairs the resource states, one row per pair "
                "with each partner's mouse symbol, so a consumer can follow a ligand "
                "to the receptors a resource pairs it with.",
                limitations=(
                    Limitation(
                        "The resource aggregates several sources; the graph reads the "
                        "pair and leaves the per-partner localisation and ontology "
                        "columns."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "One row is one ligand and receptor pair, with each partner's "
                    "mouse symbol and the resource that carried it."
                ),
            ),
        ),
    )
