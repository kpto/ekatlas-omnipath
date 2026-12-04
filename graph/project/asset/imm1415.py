"""The gene cross-references a genome-scale metabolic model states."""

from pathlib import Path

from ekatlas import (
    Asset, AssetAuthority, AssetLayout, AssetOptions, AssetProfile, Claim,
    Limitation, Meaning, Purpose,
)

SOURCES = Path(__file__).parents[3] / "sources" / "imm1415"


class Imm1415(Asset):

    options = AssetOptions(
        name="imm1415",
        version="unversioned",
        profile=AssetProfile(
            subject="the gene cross-references a genome-scale metabolic model states",
            coverage=(
                "one row per gene and the identifier it states in the gene system"
            ),
            authority=AssetAuthority.PRIMARY,
            basis=(
                "a genome-scale model shipped as one JSON document, one gene record "
                "per gene with the identifiers it states"
            ),
        ),
        layout=AssetLayout(
            kind="json",
            locator=str(SOURCES),
            format="json_records",
            properties={
                "record_key": "genes",
                "id_key": "id",
                "reference_key": "annotation",
                "systems": "ncbigene",
            },
            members={"imm1415_genes": "bigg_json__iMM1415.json"},
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Read the genes the model states, one row per gene and identifier, so "
                "a consumer can resolve a model gene onto the identifier the model "
                "states in the gene system.",
                limitations=(
                    Limitation(
                        "The model states metabolites and reactions too; the graph "
                        "reads the genes and leaves the rest, because the collection "
                        "the model belongs to states the metabolites."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "One row is one gene and one identifier the model states for it."
                ),
            ),
        ),
    )
