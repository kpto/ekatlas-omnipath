"""The cancer-driver-gene asset of one integrated resource."""

from pathlib import Path

from ekatlas import (
    Asset, AssetAuthority, AssetLayout, AssetOptions, AssetProfile, Claim,
    Limitation, Meaning, Purpose,
)

SOURCES = Path(__file__).parents[3] / "sources" / "intogen"


class Intogen(Asset):

    options = AssetOptions(
        name="intogen",
        version="unversioned",
        profile=AssetProfile(
            subject="the genes an integrated resource reports as cancer drivers",
            coverage=(
                "one row per gene, cancer type and driver role the resource reports, "
                "from its compendium of cancer genes"
            ),
            authority=AssetAuthority.DERIVED,
            basis=(
                "an integrated cancer-driver resource shipped as an archive, its "
                "compendium file one row per gene and cohort"
            ),
        ),
        layout=AssetLayout(
            kind="csv",
            locator=str(SOURCES),
            format="headered-text",
            properties={
                "delimiter": "\t",
                "all_varchar": "true",
                # The extracted file defeats the dialect sniffer; the rows read
                # with strict mode off and the ragged lines padded.
                "strict_mode": "false",
                "ignore_errors": "true",
                "null_padding": "true",
                # One file inside the shipped archive.
                "member": (
                    "2020-02-02_IntOGen-Drivers-20200213/"
                    "Compendium_Cancer_Genes.tsv"
                ),
            },
            members={"intogen_genes": "db2020__download"},
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Read the genes the resource reports as cancer drivers, one row per "
                "gene, cancer type and role, so a consumer can read in which cancer a "
                "gene is a driver and in which direction of effect.",
                limitations=(
                    Limitation(
                        "The file is the resource's compendium for one release; the "
                        "graph reads the compendium file and leaves the other files."
                    ),
                    Limitation(
                        "A row is the resource's integrated call from several methods; "
                        "the graph reads the gene, the cancer type and the role and "
                        "leaves the methods and the statistics."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "One row is one gene, cancer type and driver role the resource "
                    "reports."
                ),
            ),
        ),
    )
