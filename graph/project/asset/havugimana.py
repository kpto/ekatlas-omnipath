"""The predicted-complex asset of one proteomics resource."""

from pathlib import Path

from ekatlas import (
    Asset, AssetAuthority, AssetLayout, AssetOptions, AssetProfile, Claim,
    Limitation, Meaning, Purpose,
)

SOURCES = Path(__file__).parents[3] / "sources" / "havugimana"


class Havugimana(Asset):

    options = AssetOptions(
        name="havugimana",
        version="unversioned",
        profile=AssetProfile(
            subject="the protein complexes a proteomics resource predicts",
            coverage=(
                "one row per predicted complex, with the subunits it lists and the "
                "size the resource states"
            ),
            authority=AssetAuthority.PRIMARY,
            basis=(
                "an affinity-purification complex prediction in a legacy workbook, one "
                "row per complex"
            ),
        ),
        layout=AssetLayout(
            kind="xls",
            locator=str(SOURCES),
            format="xls",
            properties={"sheet": "Predicted_complexes", "skip": "2"},
            members={"havugimana_rows": "url_rescued__havugimana2012-mmc3.xls"},
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Read the complexes the resource predicts, one row per complex, with "
                "the subunits it lists, so a consumer can follow a complex to its "
                "members.",
                limitations=(
                    Limitation(
                        "The complex is a prediction from an affinity-purification "
                        "experiment, not a curated or measured assembly."
                    ),
                    Limitation(
                        "The subunits are a list inside one column; the graph splits "
                        "the list, so its stated order is not membership order or "
                        "stoichiometry."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "One row is one predicted complex and the subunits the resource "
                    "lists for it."
                ),
            ),
        ),
    )
