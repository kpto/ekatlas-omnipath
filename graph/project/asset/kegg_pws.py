"""The pathway-commons KEGG gene-set asset."""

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

SOURCES = Path(__file__).parents[3] / "sources" / "kegg_pws"


class KeggPws(Asset):

    options = AssetOptions(
        name="kegg_pws",
        version="unversioned",
        profile=AssetProfile(
            subject="KEGG pathways and the UniProt proteins each lists",
            coverage=(
                "the human KEGG pathways a pathway database re-exports, one line per "
                "pathway with its identifier, its description and its protein list"
            ),
            authority=AssetAuthority.DERIVED,
            basis=(
                "a pathway database's gene-set export, one line per pathway and a "
                "tab-separated list of UniProt accessions"
            ),
        ),
        layout=AssetLayout(
            kind="gmt",
            locator=str(SOURCES),
            format="gmt",
            members={
                "kegg_gene_sets": "pw_annot__PathwayCommons12.kegg.uniprot.gmt.gz"
            },
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Read the KEGG pathways the file lists and the proteins each places "
                "in it, so a consumer can follow a protein to the pathway it takes "
                "part in.",
                limitations=(
                    Limitation(
                        "The file is a pathway database's re-export of KEGG, not KEGG "
                        "itself, and the list states membership only: no reaction, "
                        "order or direction."
                    ),
                    Limitation(
                        "The description states the pathway's name and the organism; "
                        "the graph reads both from it."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "One line is one pathway with its identifier, description and "
                    "protein list."
                ),
            ),
        ),
    )
