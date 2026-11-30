"""The curated drug-target interaction asset."""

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

SOURCES = Path(__file__).parents[3] / "sources" / "drugcentral"


class DrugCentral(Asset):

    options = AssetOptions(
        name="drugcentral",
        version="unversioned",
        profile=AssetProfile(
            subject="small-molecule to target interactions",
            coverage=(
                "drugs and the protein targets a curated resource records, with the "
                "activity it measured and the action it states"
            ),
            authority=AssetAuthority.PRIMARY,
            basis="a curated resource, one row per drug, target and measured activity",
        ),
        layout=AssetLayout(
            kind="csv",
            locator=str(SOURCES),
            format="headered-text",
            properties={"delimiter": "\t"},
            members={
                "drug_targets": (
                    "drug.target.interaction.tsv.gz__drug.target.interaction.tsv.gz"
                )
            },
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Read the drug-target interactions a curated resource records, with the "
                "activity it measured and the action it states.",
                limitations=(
                    Limitation(
                        "A row is one measured activity in one assay; the value's unit "
                        "and type are the source's, and the graph does not convert or "
                        "compare them."
                    ),
                    Limitation(
                        "The resource names the drug and gives it an identifier of its "
                        "own; the graph keys the drug in that system and does not "
                        "resolve it onto another."
                    ),
                ),
            ),
            claims=(
                Claim("One row is one drug, target and measured activity."),
            ),
        ),
    )
