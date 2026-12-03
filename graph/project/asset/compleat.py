"""The predicted-complex asset of one text-mining resource."""

from pathlib import Path

from ekatlas import (
    Asset, AssetAuthority, AssetLayout, AssetOptions, AssetProfile, Claim,
    Limitation, Meaning, Purpose,
)

SOURCES = Path(__file__).parents[3] / "sources" / "compleat"


class Compleat(Asset):

    options = AssetOptions(
        name="compleat",
        version="unversioned",
        profile=AssetProfile(
            subject="the protein complexes a text-mining resource predicts",
            coverage=(
                "one row per predicted complex, with its name, its basis and the genes "
                "it lists"
            ),
            authority=AssetAuthority.PRIMARY,
            basis=(
                "a predicted-complex resource, one row per complex with a "
                "space-separated gene list"
            ),
        ),
        layout=AssetLayout(
            kind="csv",
            locator=str(SOURCES),
            format="headered-text",
            properties={
                "delimiter": "\t",
                # The file states no header, so the columns are fixed by position;
                # one short line is padded rather than refused.
                "header": "false",
                "all_varchar": "true",
                "null_padding": "true",
                # Some values contain literal double quotes; the file quotes
                # nothing, so the reader must not treat a quote as an open quote.
                "quote": "none",
                "escape": "none",
            },
            members={"compleat_rows": "rescued__compleat.tsv"},
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Read the complexes the resource predicts, one row per complex, with "
                "the genes it lists, so a consumer can follow a complex to its members.",
                limitations=(
                    Limitation(
                        "The complex is a prediction from a protein-interaction network "
                        "and text mining, not a curated or measured assembly."
                    ),
                    Limitation(
                        "The genes are a space-separated list inside one column; the "
                        "graph splits the list, so its stated order is not membership "
                        "order or stoichiometry."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "One row is one predicted complex and the genes the resource lists "
                    "for it."
                ),
            ),
        ),
    )
