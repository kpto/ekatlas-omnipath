"""The gene to Ensembl protein mapping asset."""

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

SOURCES = Path(__file__).parents[3] / "sources" / "gene2ensembl"


class Gene2Ensembl(Asset):

    options = AssetOptions(
        name="gene2ensembl",
        version="unversioned",
        profile=AssetProfile(
            subject="gene identifiers and the Ensembl records they name",
            coverage=(
                "human genes with the Ensembl gene, transcript and protein "
                "identifiers the table relates to each one"
            ),
            authority=AssetAuthority.REFERENCE,
            basis="a cross-reference table, one row per gene and transcript record",
        ),
        layout=AssetLayout(
            kind="csv",
            locator=str(SOURCES),
            format="headered-text",
            properties={
                "delimiter": "\t",
                # The table covers every organism; the graph reads the human rows.
                "where": "tax_id = '9606'",
            },
            members={"gene_records": "url__gene2ensembl.gz"},
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Read which Ensembl protein identifier a human gene names, so a source "
                "that keys its records by Ensembl protein can be read in a gene key.",
                limitations=(
                    Limitation(
                        "The table is a cross-reference, not a claim about the gene; it "
                        "states no function and no interaction."
                    ),
                    Limitation(
                        "A gene can name several transcripts and proteins, so the same "
                        "protein identifier appears beside one gene identifier only."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "One row is one gene and one transcript record the table relates."
                ),
            ),
        ),
    )
