"""The oncogenic-signature gene-set asset of one curated collection."""

from pathlib import Path

from ekatlas import (
    Asset, AssetAuthority, AssetLayout, AssetOptions, AssetProfile, Claim,
    Limitation, Meaning, Purpose,
)

SOURCES = Path(__file__).parents[3] / "sources" / "msigdb"


class MsigdbC6(Asset):

    options = AssetOptions(
        name="msigdb_c6",
        version="7_5_1",
        profile=AssetProfile(
            subject="the oncogenic-signature gene sets a curated collection states",
            coverage=(
                "one line per gene set, with its name and the genes it lists, from the "
                "collection's oncogenic-signature file"
            ),
            authority=AssetAuthority.DERIVED,
            basis=(
                "a curated gene-set collection shipped as an archive of gene-set "
                "files; the graph reads the oncogenic-signature file, one line per set"
            ),
        ),
        layout=AssetLayout(
            kind="gmt",
            locator=str(SOURCES),
            format="gmt",
            properties={
                "member": (
                    "msigdb_v7.5.1_files_to_download_locally/msigdb_v7.5.1_GMTs/"
                    "c6.all.v7.5.1.symbols.gmt"
                )
            },
            members={
                "msigdb_c6_sets": (
                    "msigdb_v7.5.1_files_to_download_locally.zip"
                )
            },
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Read the oncogenic-signature gene sets the collection states, one line "
                "per set, so a consumer can follow a gene to the signatures that place "
                "it.",
                limitations=(
                    Limitation(
                        "A set is a perturbation signature that changes a cancer "
                        "phenotype, not a curated pathway."
                    ),
                    Limitation(
                        "The list states membership only, and the file's second column "
                        "is the set's web page, not a name."
                    ),
                ),
            ),
            claims=(
                Claim("One line is one gene set and the genes it lists."),
            ),
        ),
    )
