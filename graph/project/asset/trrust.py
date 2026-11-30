"""The curated transcription factor target asset, with a stated direction."""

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

SOURCES = Path(__file__).parents[3] / "sources" / "trrust"


class Trrust(Asset):

    options = AssetOptions(
        name="trrust",
        version="unversioned",
        profile=AssetProfile(
            subject="transcription factor to target gene regulations",
            coverage=(
                "human transcription factor and target gene pairs, with the direction "
                "the resource states and the publications behind it"
            ),
            authority=AssetAuthority.PRIMARY,
            basis=(
                "a curated regulation resource, one row per pair, direction and "
                "publication"
            ),
        ),
        layout=AssetLayout(
            kind="csv",
            locator=str(SOURCES),
            format="headered-text",
            properties={"delimiter": "\t", "header": "false"},
            members={"tf_targets": "human__trrust_rawdata.human.tsv"},
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Read the regulations a curated resource states, one row per pair, "
                "direction and publication, so the regulation layer can count a source "
                "that states a direction.",
                limitations=(
                    Limitation(
                        "A row states a pair, a direction and a publication; the graph "
                        "reads one row per pair and stated direction, so a pair the "
                        "resource states in more than one publication appears once."
                    ),
                    Limitation(
                        "The resource states the direction in its own words, including "
                        "unknown; the graph carries the words it writes rather than "
                        "mapping them onto a vocabulary."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "One row is one regulator, target, direction and publication the "
                    "resource states."
                ),
            ),
        ),
    )
