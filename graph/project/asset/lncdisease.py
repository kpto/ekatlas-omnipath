"""The long-non-coding-RNA associations a curated resource records."""

from pathlib import Path

from ekatlas import (
    Asset, AssetAuthority, AssetLayout, AssetOptions, AssetProfile, Claim,
    Limitation, Meaning, Purpose,
)

SOURCES = Path(__file__).parents[3] / "sources" / "lncdisease"


class Lncdisease(Asset):

    options = AssetOptions(
        name="lncdisease",
        version="unversioned",
        profile=AssetProfile(
            subject="the long-non-coding-RNA associations a curated resource records",
            coverage=(
                "one row per association, with the long non-coding RNA, the gene, the "
                "kind of association and the organism"
            ),
            authority=AssetAuthority.PRIMARY,
            basis=(
                "a curated resource of long-non-coding-RNA associations, one row per "
                "association with no header line"
            ),
        ),
        layout=AssetLayout(
            kind="csv",
            locator=str(SOURCES),
            format="headered-text",
            properties={
                "delimiter": "\t",
                # The file states no header line, so the fields are fixed by their
                # position on each row.
                "header": "false",
                "auto_detect": "false",
            },
            members={
                "lncdisease_rows": "url_rescued__LncRNADisease_data2.txt"
            },
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Read the associations the resource records, one row per long "
                "non-coding RNA and gene, so a consumer can follow which RNAs a "
                "resource associates with a gene.",
                limitations=(
                    Limitation(
                        "The resource records associations across organisms; the graph "
                        "reads the human rows, because a gene symbol alone does not "
                        "state its organism."
                    ),
                    Limitation(
                        "The association's kind is the resource's own word and is "
                        "carried as stated."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "One row is one long non-coding RNA and gene the resource "
                    "associates, with the kind and the organism."
                ),
            ),
        ),
    )
