"""The literature-derived interaction asset."""

from pathlib import Path

from ekatlas import (
    Asset, AssetAuthority, AssetLayout, AssetOptions, AssetProfile, Claim,
    Limitation, Meaning, Purpose,
)

SOURCES = Path(__file__).parents[3] / "sources" / "hid"


class Hid(Asset):

    options = AssetOptions(
        name="hid",
        version="unversioned",
        profile=AssetProfile(
            subject="interactions assembled from the literature",
            coverage="human gene pairs a literature-derived resource states, with no reference per row",
            authority=AssetAuthority.DERIVED,
            basis="a literature-derived resource, one row per gene pair",
        ),
        layout=AssetLayout(
            kind="csv",
            locator=str(SOURCES),
            format="headered-text",
            properties={"delimiter": "\t", "header": "false"},
            members={"literature_interactions": "lit-bm__Lit-BM.tsv"},
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Read the gene pairs a literature-derived resource states, one row per pair.",
                limitations=(
                    Limitation(
                        "A row states two gene identifiers and nothing else: no reference, no method and no direction, so the graph cannot say why the pair is stated."
                    ),
                    Limitation(
                        "The identifiers are Ensembl gene identifiers, a system the graph's other interaction sources do not use, so its pairs do not merge with theirs."
                    ),
                ),
            ),
            claims=(Claim("One row is one pair of genes the resource states."),),
        ),
    )
