"""The curated non-coding RNA to cell-death-gene asset."""

from pathlib import Path

from ekatlas import (
    Asset, AssetAuthority, AssetLayout, AssetOptions, AssetProfile, Claim,
    Limitation, Meaning, Purpose,
)

SOURCES = Path(__file__).parents[3] / "sources" / "ncrdeathdb"


class NcRDeathDb(Asset):

    options = AssetOptions(
        name="ncrdeathdb",
        version="unversioned",
        profile=AssetProfile(
            subject="non-coding RNAs reported to act on genes of cell death",
            coverage=(
                "one row per non-coding RNA, gene, effect and reference, with the "
                "kind of non-coding RNA the row states"
            ),
            authority=AssetAuthority.PRIMARY,
            basis=(
                "a curated resource, one row per non-coding RNA, target gene, effect, "
                "organism and reference"
            ),
        ),
        layout=AssetLayout(
            kind="csv",
            locator=str(SOURCES),
            format="headered-text",
            properties={
                "delimiter": "\t",
                "all_varchar": "true",
                "strict_mode": "false",
                "null_padding": "true",
                # A byte sequence the row cannot decode as utf-8.
                "ignore_errors": "true",
            },
            members={"ncrdeath_rows": "url_rescued__ncRDeathDB_allNcRNACelldeathData.txt"},
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Read the actions the resource reports between a non-coding RNA and a "
                "gene of cell death, with the kind of RNA, the effect and the reference.",
                limitations=(
                    Limitation(
                        "The file states many annotation columns for each row; the graph "
                        "reads the RNA, its kind, the gene, the effect, the organism and "
                        "the reference."
                    ),
                    Limitation(
                        "The rows mix organisms, so a pair stated in one is not stated "
                        "for another."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "One row is one non-coding RNA, target gene, effect, organism and "
                    "reference the resource records."
                ),
            ),
        ),
    )
