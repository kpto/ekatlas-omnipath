"""The protein-classification asset of one proteomics resource."""

from pathlib import Path

from ekatlas import (
    Asset, AssetAuthority, AssetLayout, AssetOptions, AssetProfile, Claim,
    Limitation, Meaning, Purpose,
)

SOURCES = Path(__file__).parents[3] / "sources" / "almen2009"


class Almen2009(Asset):

    options = AssetOptions(
        name="almen2009",
        version="unversioned",
        profile=AssetProfile(
            subject="the class a proteomics resource assigns each human protein",
            coverage=(
                "one row per protein, with its main class, its class code and the "
                "identifiers the resource states"
            ),
            authority=AssetAuthority.PRIMARY,
            basis=(
                "a curated human proteome classification in a legacy workbook, one row "
                "per protein"
            ),
        ),
        layout=AssetLayout(
            kind="xls",
            locator=str(SOURCES),
            format="xls",
            properties={"sheet": "Data"},
            members={"almen2009_rows": "url__12915_2009_258_MOESM1_ESM.xls"},
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Read the class the resource assigns each protein, one row per "
                "protein, so a consumer can read whether a protein is an enzyme, a "
                "receptor or a transporter.",
                limitations=(
                    Limitation(
                        "The resource keys each protein by its interaction-partner "
                        "identifier; the graph reads that as the protein's key in that "
                        "system."
                    ),
                    Limitation(
                        "The classification is the resource's own; the graph reads the "
                        "main class and leaves the numeric class code and the topology "
                        "predictions."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "One row is one protein and the class the resource assigns it."
                ),
            ),
        ),
    )
