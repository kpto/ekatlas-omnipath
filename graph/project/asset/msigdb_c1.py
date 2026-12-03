"""The positional gene-set asset of one curated collection."""

from pathlib import Path

from ekatlas import (
    Asset, AssetAuthority, AssetLayout, AssetOptions, AssetProfile, Claim,
    Limitation, Meaning, Purpose,
)

SOURCES = Path(__file__).parents[3] / "sources" / "msigdb"


class MsigdbC1(Asset):

    options = AssetOptions(
        name="msigdb_c1",
        version="7_5_1",
        profile=AssetProfile(
            subject="the positional gene sets a curated collection states",
            coverage=(
                "one line per gene set, with its name and the genes it lists, from the "
                "collection's positional file"
            ),
            authority=AssetAuthority.REFERENCE,
            basis=(
                "a curated gene-set collection shipped as an archive of gene-set "
                "files; the graph reads the positional file, one line per set"
            ),
        ),
        layout=AssetLayout(
            kind="gmt",
            locator=str(SOURCES),
            format="gmt",
            properties={
                "member": (
                    "msigdb_v7.5.1_files_to_download_locally/msigdb_v7.5.1_GMTs/"
                    "c1.all.v7.5.1.symbols.gmt"
                )
            },
            members={
                "msigdb_c1_sets": (
                    "msigdb_v7.5.1_files_to_download_locally.zip"
                )
            },
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Read the positional gene sets the collection states, one line per set, "
                "so a consumer can follow a gene to the chromosome region that places "
                "it.",
                limitations=(
                    Limitation(
                        "A set is a cytogenetic band's genes, not a pathway; the graph "
                        "reads it as a set."
                    ),
                    Limitation(
                        "The list states membership only, and the file's second column is "
                        "the set's web page, not a name."
                    ),
                ),
            ),
            claims=(
                Claim("One line is one gene set and the genes it lists."),
            ),
        ),
    )
