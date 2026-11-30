"""The gene-to-phenotype asset."""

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

SOURCES = Path(__file__).parents[3] / "sources" / "hpo"


class HpoGenes(Asset):

    options = AssetOptions(
        name="hpo_genes",
        version="unversioned",
        profile=AssetProfile(
            subject="phenotypes recorded for a gene",
            coverage="human genes with the phenotypes, frequencies and disease contexts recorded for them",
            authority=AssetAuthority.DERIVED,
            basis="an ontology consortium's annotation file, one row per gene and phenotype",
        ),
        layout=AssetLayout(
            kind="csv",
            locator=str(SOURCES),
            format="headered-text",
            properties={"delimiter": "\t"},
            members={"hpo_annotations": "gene__genes_to_phenotype.txt"},
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Read the phenotypes recorded for a human gene, one row per gene, "
                "phenotype and disease context, so a consumer can read what a gene's "
                "variation is recorded to affect.",
                limitations=(
                    Limitation(
                        "A row is an association the consortium assembled from "
                        "annotations; it states no patient and no measurement."
                    ),
                    Limitation(
                        "The row states a frequency as words or a range and a disease "
                        "identifier; the graph reads the pair and the disease, not the "
                        "frequency."
                    ),
                ),
            ),
            claims=(
                Claim("One row is one gene, phenotype and disease context the file states."),
            ),
        ),
    )
