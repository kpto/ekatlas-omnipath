"""The curated microRNA-to-target asset."""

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

SOURCES = Path(__file__).parents[3] / "sources" / "mirdeathdb"


class MirDeathDb(Asset):

    options = AssetOptions(
        name="mirdeathdb",
        version="unversioned",
        profile=AssetProfile(
            subject="microRNA to target gene interactions",
            coverage=(
                "curated microRNA-target pairs in one biological process, with the "
                "reported effect, the organism and a reference"
            ),
            authority=AssetAuthority.PRIMARY,
            basis=(
                "a curated resource, one row per microRNA, target gene and reference"
            ),
        ),
        layout=AssetLayout(
            kind="csv",
            locator=str(SOURCES),
            format="headered-text",
            properties={"delimiter": "\t"},
            members={"mirna_target_pairs": "url_rescued__miRDeathDB_all_data.txt"},
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Read the microRNA-target interactions a curated resource states, with "
                "the effect, the organism and the reference it gives.",
                limitations=(
                    Limitation(
                        "The resource covers one biological process and is small; the "
                        "larger microRNA-target resources in scope are not available, "
                        "so this layer is thinner than the others."
                    ),
                    Limitation(
                        "The resource also states identification numbers, tissue, "
                        "pathway and synonyms, which the graph does not read yet, so a "
                        "row carries the microRNA's name and no accession."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "One row is one microRNA, target gene, effect and reference the "
                    "resource records."
                ),
            ),
        ),
    )
