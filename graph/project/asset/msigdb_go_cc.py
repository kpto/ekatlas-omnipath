"""The GO cellular-component gene-set asset of one curated collection."""

from pathlib import Path

from ekatlas import (
    Asset, AssetAuthority, AssetLayout, AssetOptions, AssetProfile, Claim,
    Limitation, Meaning, Purpose,
)

SOURCES = Path(__file__).parents[3] / "sources" / "msigdb"


class MsigdbGoCc(Asset):

    options = AssetOptions(
        name="msigdb_go_cc",
        version="7_5_1",
        profile=AssetProfile(
            subject="the cellular-component gene sets a curated collection states",
            coverage=(
                "one line per gene set, with its name and the genes it lists, from the "
                "collection's GO cellular-component file"
            ),
            authority=AssetAuthority.REFERENCE,
            basis=(
                "a curated gene-set collection shipped as an archive of gene-set "
                "files; the graph reads the GO cellular-component file, one line per set"
            ),
        ),
        layout=AssetLayout(
            kind="gmt",
            locator=str(SOURCES),
            format="gmt",
            properties={
                "member": (
                    "msigdb_v7.5.1_files_to_download_locally/msigdb_v7.5.1_GMTs/"
                    "c5.go.cc.v7.5.1.symbols.gmt"
                )
            },
            members={
                "msigdb_go_cc_sets": (
                    "msigdb_v7.5.1_files_to_download_locally.zip"
                )
            },
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Read the cellular-component gene sets the collection states, one line "
                "per set, so a consumer can follow a gene to the compartments that place "
                "it.",
                limitations=(
                    Limitation(
                        "The file is one collection of the resource; the graph reads the "
                        "GO cellular-component file and leaves the others."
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
