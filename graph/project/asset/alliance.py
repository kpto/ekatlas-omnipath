"""The gene ortholog pairs an alliance of model-organism resources states."""

from pathlib import Path

from ekatlas import (
    Asset, AssetAuthority, AssetLayout, AssetOptions, AssetProfile, Claim,
    Limitation, Meaning, Purpose,
)

SOURCES = Path(__file__).parents[3] / "sources" / "alliance"


class Alliance(Asset):

    options = AssetOptions(
        name="alliance",
        version="9_0_0",
        profile=AssetProfile(
            subject="the gene ortholog pairs an alliance of model-organism resources states",
            coverage=(
                "one row per ortholog pair, with each gene's identifier, symbol and "
                "species and the algorithms that support the pair, from the alliance's "
                "stringent combined file"
            ),
            authority=AssetAuthority.DERIVED,
            basis=(
                "an alliance of model-organism resources shipped as one gap-separated "
                "file of ortholog pairs, one row per pair"
            ),
        ),
        layout=AssetLayout(
            kind="csv",
            locator=str(SOURCES),
            format="headered-text",
            properties={
                "delimiter": "\t",
                # The file opens with a commented provenance block before its header.
                "skip": "15",
                "all_varchar": "true",
            },
            members={
                "alliance_ortholog_rows": (
                    "download__ORTHOLOGY-ALLIANCE_COMBINED.tsv.gz"
                )
            },
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Read the ortholog pairs the alliance states, one row per pair with the "
                "two genes' symbols and species, so a consumer can follow a gene to its "
                "orthologs in the alliance's species.",
                limitations=(
                    Limitation(
                        "The file holds the alliance's stringent combined set, one row "
                        "per pair; a pair's supporting algorithms are read as stated."
                    ),
                    Limitation(
                        "The graph reads each gene's symbol and species and leaves its "
                        "identifier and the alignment behind the pair."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "One row is one ortholog pair, with each gene's identifier, symbol "
                    "and species and the algorithms that support it."
                ),
            ),
        ),
    )
