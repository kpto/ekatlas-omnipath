"""The curated gene-disease association asset."""

from pathlib import Path

from ekatlas import (
    Asset,
    AssetAuthority,
    AssetLayout,
    AssetOptions,
    AssetProfile,
    Limitation,
    Meaning,
    Purpose,
)

SOURCES = Path(__file__).parents[3] / "sources" / "disgenet"


class Disgenet(Asset):

    options = AssetOptions(
        name="disgenet",
        version="unversioned",
        profile=AssetProfile(
            subject="curated molecule to disease associations",
            coverage="genes and the diseases or phenotypes a curated resource links them to",
            authority=AssetAuthority.DERIVED,
            basis=(
                "an association resource that scores and merges several curations, "
                "one row per gene, disease and asserting curation"
            ),
        ),
        layout=AssetLayout(
            kind="csv",
            locator=str(SOURCES),
            format="headered-text",
            properties={"delimiter": "\t"},
            members={
                "gene_disease": (
                    "curated__disgenet_curated_gene_disease_associations.tsv.gz"
                )
            },
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Read the disease and phenotype associations a curated resource "
                "states for a gene.",
                limitations=(
                    Limitation(
                        "The rows are associations the resource scored and merged; an "
                        "association is not a mechanism or a clinical statement."
                    ),
                ),
            ),
        ),
    )
