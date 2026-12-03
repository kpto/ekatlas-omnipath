"""The gene cross-reference asset of one genome authority."""

from pathlib import Path

from ekatlas import (
    Asset, AssetAuthority, AssetLayout, AssetOptions, AssetProfile, Claim,
    Limitation, Meaning, Purpose,
)

SOURCES = Path(__file__).parents[3] / "sources" / "gene2ensembl"


class Gene2Ensembl(Asset):

    options = AssetOptions(
        name="gene2ensembl",
        version="unversioned",
        profile=AssetProfile(
            subject="the cross-reference between a gene identifier and a genome-system identifier",
            coverage=(
                "the human rows, one per gene identifier and the genome-system "
                "identifier the authority maps it to"
            ),
            authority=AssetAuthority.REFERENCE,
            basis=(
                "a genome authority's mapping file, one row per gene identifier with "
                "its genome-system identifier"
            ),
        ),
        layout=AssetLayout(
            kind="csv",
            locator=str(SOURCES),
            format="headered-text",
            properties={
                "delimiter": "\t",
                "all_varchar": "true",
                # The file mixes organisms; the graph reads the human rows.
                "where": "tax_id = '9606'",
            },
            members={"gene2ensembl_mapping": "url__gene2ensembl.gz"},
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Read the authority's cross-reference for human genes, one row per "
                "gene identifier and its genome-system identifier, so a consumer can "
                "resolve a molecule key onto the genome system the graph's other "
                "sources use.",
                limitations=(
                    Limitation(
                        "The file mixes organisms; the graph reads the human slice and "
                        "not the rows stated for another organism."
                    ),
                    Limitation(
                        "The graph reads the gene-level rows and leaves the transcript "
                        "and protein identifiers."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "One row is one gene identifier and the genome-system identifier "
                    "the authority maps it to."
                ),
            ),
        ),
    )
