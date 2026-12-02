"""The curated transcription factor binding-site asset."""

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

SOURCES = Path(__file__).parents[3] / "sources" / "pazar"


class Pazar(Asset):

    options = AssetOptions(
        name="pazar",
        version="unversioned",
        profile=AssetProfile(
            subject="transcription factor binding sites and the gene each is assigned to",
            coverage=(
                "the resource's human rows whose protein name is a bare gene symbol, "
                "one row per site with the factor, the target gene, its position and "
                "the assay"
            ),
            authority=AssetAuthority.PRIMARY,
            basis=(
                "a curated resource shipped as one file per dataset, one row per "
                "binding site with the factor, the target gene's Ensembl identifier, "
                "the position, the assay and the references"
            ),
        ),
        layout=AssetLayout(
            kind="csv",
            locator=str(SOURCES),
            format="headered-text",
            properties={
                "delimiter": "\t",
                "header": "false",
                "member": "*.csv",
                "all_varchar": "true",
                "null_padding": "true",
                "strict_mode": "false",
                "where": (
                    "organism = 'Homo sapiens' AND "
                    "regexp_matches(tf_protein, '^[A-Z0-9-]+_HUMAN$')"
                ),
            },
            members={"pazar_tf_targets": "url_rescued__pazar_tftargets.zip"},
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Read the transcription factor binding sites the resource records, "
                "with the factor, the target gene, its position and the assay, so a "
                "consumer can follow a factor to the genes its sites are assigned to.",
                limitations=(
                    Limitation(
                        "The resource ships one table per dataset inside one archive; "
                        "the graph reads them as one table and keeps the dataset each "
                        "row came from."
                    ),
                    Limitation(
                        "The factor is named by a protein-name stub such as "
                        "'SRF_HUMAN', not by a nomenclature identifier; the graph "
                        "reads only the rows whose stub is a bare symbol and human, "
                        "and states the symbol as the resource writes it."
                    ),
                    Limitation(
                        "The target gene is stated as an Ensembl gene identifier; the "
                        "graph holds no map from it, so the target is keyed in that "
                        "system."
                    ),
                    Limitation(
                        "A row's last columns state the assay and the references, not "
                        "an effect on the gene."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "One row is one binding site: the factor, the target gene, its "
                    "position, the dataset, the assay and the references."
                ),
            ),
        ),
    )
