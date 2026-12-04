"""The genes a self-renewal screen states about haematopoietic cells."""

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


class Kirouac2010SelfRenewal(Asset):

    options = AssetOptions(
        name="kirouac2010_selfrenewal",
        version="unversioned",
        profile=AssetProfile(
            subject="the genes a screen reports about blood stem-cell self-renewal",
            coverage=(
                "one row per gene, with its localisation class and its flag in the "
                "self-renewal and proliferation screens"
            ),
            authority=AssetAuthority.PRIMARY,
            basis=(
                "a published supplement, one workbook of several tables; the "
                "self-renewal table is read by its sheet"
            ),
        ),
        layout=AssetLayout(
            kind="xls",
            locator=str(SOURCES),
            format="xls",
            properties={"sheet": "S14", "skip": "1"},
            members={
                "kirouac_selfrenewal": "url_rescued__kirouac2010-supplement.xls"
            },
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Read the genes a screen reports about blood stem-cell self-renewal, "
                "one row per gene, so a consumer can read which genes a study places "
                "with self-renewal or proliferation and where.",
                limitations=(
                    Limitation(
                        "The workbook holds several other tables, of gene sets, "
                        "comparisons, processes, pathways and further gene lists; the "
                        "graph reads the self-renewal table and not those."
                    ),
                    Limitation(
                        "The flag is the study's own screen result, not a measurement "
                        "in any cell."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "One row is one gene, with its localisation class and its flag in "
                    "the self-renewal and proliferation screens."
                ),
            ),
        ),
    )
