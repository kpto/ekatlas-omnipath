"""The curated gene identifier and symbol list asset."""

from pathlib import Path

from ekatlas import (
    Asset, AssetAuthority, AssetLayout, AssetOptions, AssetProfile, Claim,
    Limitation, Meaning, Purpose,
)

SOURCES = Path(__file__).parents[3] / "sources" / "ensembl"


class Ensembl(Asset):

    options = AssetOptions(
        name="ensembl",
        version="unversioned",
        profile=AssetProfile(
            subject="gene identifiers and the symbols they name",
            coverage=(
                "one row per human gene with the identifier the genome system "
                "assigns it and the symbol it states"
            ),
            authority=AssetAuthority.REFERENCE,
            basis=(
                "a genome system's own export, one row per gene with its identifier "
                "and its symbol"
            ),
        ),
        layout=AssetLayout(
            kind="csv",
            locator=str(SOURCES),
            format="headered-text",
            properties={
                "delimiter": "\t",
                "header": "false",
                "all_varchar": "true",
                "strict_mode": "false",
                "null_padding": "true",
                # The file ends with the export tool's own trailer line.
                "where": "ensembl_gene LIKE 'ENSG%'",
            },
            members={"ensembl_genes": "biomart_gene_hsapiens__martservice"},
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Read the identifier and the symbol the genome system states for each "
                "gene, so a consumer holding either can reach the other.",
                limitations=(
                    Limitation(
                        "The file states an identifier and a symbol and no header; the "
                        "two fields are fixed by position."
                    ),
                    Limitation(
                        "The resource also ships an orthology file and an array-type "
                        "list; the graph reads neither."
                    ),
                ),
            ),
            claims=(
                Claim("One row is one gene with its identifier and its symbol."),
            ),
        ),
    )
