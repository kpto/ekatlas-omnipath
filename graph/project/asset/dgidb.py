"""The curated drug-to-gene interaction asset."""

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

SOURCES = Path(__file__).parents[3] / "sources" / "dgidb"


class Dgidb(Asset):

    options = AssetOptions(
        name="dgidb",
        version="unversioned",
        profile=AssetProfile(
            subject="small-molecule to molecule interactions",
            coverage=(
                "drugs and the genes a curated resource reports them interacting "
                "with, with the source and the reported action where one is stated"
            ),
            authority=AssetAuthority.DERIVED,
            basis=(
                "a resource that merges drug-gene interaction databases, one row per "
                "gene, drug, asserting database and reported action"
            ),
        ),
        layout=AssetLayout(
            kind="csv",
            locator=str(SOURCES),
            format="headered-text",
            properties={"delimiter": "\t", "nullstr": "NULL"},
            members={"interactions": "interactions__interactions.tsv"},
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Read the interactions a merged resource reports between a "
                "small-molecule drug and a gene, with the asserting database and the "
                "reported action.",
                limitations=(
                    Limitation(
                        "The resource also states the drug's clinical flags and the "
                        "identifier systems it merged; the graph does not read those "
                        "columns, so a row carries neither approval status nor the "
                        "identifier it came from beyond the drug's own identifier."
                    ),
                    Limitation(
                        "The action column is the asserting database's own vocabulary "
                        "and the graph does not map it onto one, so two databases' "
                        "words for one action stay distinct."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "One row is one gene, drug, asserting database and reported action "
                    "the resource merges."
                ),
            ),
        ),
    )
