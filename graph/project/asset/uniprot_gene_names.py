"""The authority's identifier mapping, one identifier system at a time.

The mapping file states dozens of systems in one long table. Each system the
graph reads is its own asset, declaring the one system it reads, so the rows a
relation sees are exactly the rows it is about.
"""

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

SOURCES = Path(__file__).parents[3] / "sources" / "uniprot_idmap_ftp"


def _layout(member: str, system: str) -> AssetLayout:
    return AssetLayout(
        kind="csv",
        locator=str(SOURCES),
        format="headered-text",
        properties={
            "delimiter": "\t",
            "header": "false",
            "where": f"id_type = '{system}'",
        },
        members={member: "url__HUMAN_9606_idmapping.dat.gz"},
    )


class UniprotGeneNames(Asset):

    options = AssetOptions(
        name="uniprot_gene_names",
        version="unversioned",
        profile=AssetProfile(
            subject="protein accessions and the gene names they correspond to",
            coverage="human protein accessions and the gene name the authority maps to each",
            authority=AssetAuthority.REFERENCE,
            basis="a cross-reference table, one row per accession and gene name",
        ),
        layout=_layout("gene_names", "Gene_Name"),
        meaning=Meaning(
            purpose=Purpose(
                "Read which gene name the authority maps to a human protein accession, so "
                "a consumer can treat an accession and a symbol as one molecule.",
                limitations=(
                    Limitation(
                        "The table is a cross-reference, not a claim about the protein; it "
                        "states no function and no interaction."
                    ),
                ),
            ),
            claims=(Claim("One row is one accession and one gene name mapped to it."),),
        ),
    )
