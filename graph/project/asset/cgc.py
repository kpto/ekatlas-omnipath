"""The cancer gene census asset of one curation."""

from pathlib import Path

from ekatlas import (
    Asset, AssetAuthority, AssetLayout, AssetOptions, AssetProfile, Claim,
    Limitation, Meaning, Purpose,
)

SOURCES = Path(__file__).parents[3] / "sources" / "cgc"


class Cgc(Asset):

    options = AssetOptions(
        name="cgc",
        version="unversioned",
        profile=AssetProfile(
            subject="the genes a curation lists as implicated in cancer",
            coverage=(
                "one row per gene, with the role it plays in cancer, the tier it is "
                "assigned and the tumour types it is stated for"
            ),
            authority=AssetAuthority.PRIMARY,
            basis=(
                "a curated census, one row per gene with its role and the evidence "
                "class"
            ),
        ),
        layout=AssetLayout(
            kind="csv",
            locator=str(SOURCES),
            format="headered-text",
            properties={"delimiter": "\t", "all_varchar": "true"},
            members={"cgc_rows": "tsv_rescued__cgc.tsv"},
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Read the genes the census lists and the role each plays in cancer, so a "
                "consumer can read what the curation asserts about a gene.",
                limitations=(
                    Limitation(
                        "The census states a role, a tier and tumour types for each gene; "
                        "the graph reads the role as an annotation and not the tumour "
                        "types or the tier."
                    ),
                    Limitation(
                        "A role is the census's own word, such as 'TSG' or 'oncogene, "
                        "fusion'; the graph carries it as stated."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "One row is one gene the census lists, with the role it plays in "
                    "cancer."
                ),
            ),
        ),
    )
