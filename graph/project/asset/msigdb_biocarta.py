"""The BioCarta gene-set asset of one curated collection."""

from pathlib import Path

from ekatlas import (
    Asset, AssetAuthority, AssetLayout, AssetOptions, AssetProfile, Claim,
    Limitation, Meaning, Purpose,
)

SOURCES = Path(__file__).parents[3] / "sources" / "msigdb"


class MsigdbBiocarta(Asset):

    options = AssetOptions(
        name="msigdb_biocarta",
        version="7_5_1",
        profile=AssetProfile(
            subject="the BioCarta gene sets a curated collection states",
            coverage=(
                "one line per gene set, with its name and the genes it lists, from the "
                "collection's BioCarta-pathway file"
            ),
            authority=AssetAuthority.DERIVED,
            basis=(
                "a curated gene-set collection shipped as an archive of gene-set "
                "files; the graph reads the BioCarta-pathway file, one line per set"
            ),
        ),
        layout=AssetLayout(
            kind="gmt",
            locator=str(SOURCES),
            format="gmt",
            properties={
                "member": (
                    "msigdb_v7.5.1_files_to_download_locally/msigdb_v7.5.1_GMTs/"
                    "c2.cp.biocarta.v7.5.1.symbols.gmt"
                )
            },
            members={
                "msigdb_biocarta_sets": (
                    "msigdb_v7.5.1_files_to_download_locally.zip"
                )
            },
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Read the BioCarta gene sets the collection states, one line per set, so "
                "a consumer can follow a gene to the pathways that place it.",
                limitations=(
                    Limitation(
                        "The file is the collection's re-export of BioCarta, not "
                        "BioCarta itself."
                    ),
                    Limitation(
                        "The list states membership only: no reaction, order or "
                        "direction, and the file's second column is the set's web page, "
                        "not a name."
                    ),
                ),
            ),
            claims=(
                Claim("One line is one gene set and the genes it lists."),
            ),
        ),
    )
