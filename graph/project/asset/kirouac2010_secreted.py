"""The secreted ligands a screen states about haematopoietic cells."""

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

SOURCES = Path(__file__).parents[3] / "sources" / "kirouac2010"


class Kirouac2010Secreted(Asset):

    options = AssetOptions(
        name="kirouac2010_secreted",
        version="unversioned",
        profile=AssetProfile(
            subject="the secreted ligands a screen reports about blood stem cells",
            coverage=(
                "one row per gene, with the differential-expression condition the "
                "study reports and whether it is in the network and assayed as a protein"
            ),
            authority=AssetAuthority.PRIMARY,
            basis=(
                "a published supplement, one workbook of several tables; the secreted-"
                "ligand table is read by its sheet"
            ),
        ),
        layout=AssetLayout(
            kind="xls",
            locator=str(SOURCES),
            format="xls",
            properties={"sheet": "S13", "skip": "1"},
            members={"kirouac_secreted": "url_rescued__kirouac2010-supplement.xls"},
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Read the secreted ligands a screen reports, one row per gene, so a "
                "consumer can read which genes a study reports as differentially "
                "expressed in a blood stem-cell comparison.",
                limitations=(
                    Limitation(
                        "The workbook holds several other tables, of gene sets, "
                        "comparisons, processes, pathways and further gene lists; the "
                        "graph reads the secreted-ligand table and not those."
                    ),
                    Limitation(
                        "The condition and the assay are the study's own words and are "
                        "carried as stated."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "One row is one gene, with the condition and the assay the study "
                    "reports."
                ),
            ),
        ),
    )
