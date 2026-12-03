"""The enzyme-substrate relations a phosphatome resource curates."""

from pathlib import Path

from ekatlas import (
    Asset, AssetAuthority, AssetLayout, AssetOptions, AssetProfile, Claim,
    Limitation, Meaning, Purpose,
)

SOURCES = Path(__file__).parents[3] / "sources" / "phosphatome"


class Phosphatome(Asset):

    options = AssetOptions(
        name="phosphatome",
        version="unversioned",
        profile=AssetProfile(
            subject="the enzyme-substrate relations a phosphatome resource curates",
            coverage=(
                "one row per enzyme and substrate it curates, with the enzyme's type, "
                "the substrate's accession and residue and the evidence"
            ),
            authority=AssetAuthority.PRIMARY,
            basis=(
                "a curated phosphatome resource shipped as one workbook inside an "
                "archive; the graph reads its substrate table, one row per relation"
            ),
        ),
        layout=AssetLayout(
            kind="xlsx",
            locator=str(SOURCES),
            format="xlsx",
            properties={
                "member": "aag1796_Tables S1 to S23.xlsx",
                "sheet": "xl/worksheets/sheet22.xml",
            },
            members={
                "phosphatome_substrate_rows": (
                    "url_rescued__phosphatome-supplementary-S1-S23.zip"
                )
            },
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Read the enzyme-substrate relations the resource curates, one row per "
                "relation with the enzyme, its type, the substrate's accession and "
                "residue, so a consumer can follow which enzyme acts on which residue.",
                limitations=(
                    Limitation(
                        "The resource curates both kinases and phosphatases; the graph "
                        "reads both as an enzyme acting on the substrate and carries the "
                        "enzyme's type aside."
                    ),
                    Limitation(
                        "The graph reads the enzyme's gene symbol and the substrate's "
                        "gene symbol and residue; a partner stated as an identifier only "
                        "is not read."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "One row is one enzyme and substrate the resource curates, with the "
                    "enzyme's type, the substrate's residue and the evidence."
                ),
            ),
        ),
    )
