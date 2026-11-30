"""The BioGRID multi-validated physical interaction asset."""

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

SOURCES = Path(__file__).parents[3] / "sources" / "biogrid"


class Biogrid(Asset):

    options = AssetOptions(
        name="biogrid",
        version="unversioned",
        profile=AssetProfile(
            subject="binary physical interactions between molecules",
            coverage=(
                "multi-validated physical interactions across several organisms, "
                "one row per pair, experimental system and publication"
            ),
            authority=AssetAuthority.PRIMARY,
            basis=(
                "a curated binary interaction resource; the multi-validated set "
                "keeps pairs its own validation support"
            ),
        ),
        layout=AssetLayout(
            kind="csv",
            locator=str(SOURCES),
            format="headered-text",
            properties={
                "delimiter": "\t",
                "member": ".tab2.txt",
                "all_varchar": "true",
                "nullstr": "-",
            },
            members={
                "biological": "mv__BIOGRID-MV-Physical-LATEST.tab2.zip"
            },
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Read the binary physical interactions a curated resource states, "
                "with the experimental system and the publication behind each one.",
                limitations=(
                    Limitation(
                        "The resource states an interaction, not a measured affinity "
                        "or a direction; a physical pair carries no sign."
                    ),
                    Limitation(
                        "The rows span several organisms, so a pair stated in one "
                        "organism is not stated for another."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "One row is one pair, experimental system and publication the "
                    "resource records."
                ),
            ),
        ),
    )
