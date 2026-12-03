"""The perturbation gene-set asset of one curated collection."""

from pathlib import Path

from ekatlas import (
    Asset, AssetAuthority, AssetLayout, AssetOptions, AssetProfile, Claim,
    Limitation, Meaning, Purpose,
)

SOURCES = Path(__file__).parents[3] / "sources" / "msigdb"


class MsigdbCgp(Asset):

    options = AssetOptions(
        name="msigdb_cgp",
        version="7_5_1",
        profile=AssetProfile(
            subject="the perturbation gene sets a curated collection states",
            coverage=(
                "one line per gene set, with its name and the genes it lists, from the "
                "collection's chemical-and-genetic-perturbation file"
            ),
            authority=AssetAuthority.DERIVED,
            basis=(
                "a curated gene-set collection shipped as an archive of gene-set "
                "files; the graph reads the perturbation file, one line per set"
            ),
        ),
        layout=AssetLayout(
            kind="gmt",
            locator=str(SOURCES),
            format="gmt",
            properties={
                "member": (
                    "msigdb_v7.5.1_files_to_download_locally/msigdb_v7.5.1_GMTs/"
                    "c2.cgp.v7.5.1.symbols.gmt"
                )
            },
            members={
                "msigdb_cgp_sets": (
                    "msigdb_v7.5.1_files_to_download_locally.zip"
                )
            },
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Read the perturbation gene sets the collection states, one line per "
                "set, so a consumer can follow a gene to the perturbations that place it.",
                limitations=(
                    Limitation(
                        "A set is an experiment's genes, not a curated pathway; the graph "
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
