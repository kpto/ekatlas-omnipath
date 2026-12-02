"""The curated metabolic-model metabolite asset."""

from pathlib import Path

from ekatlas import (
    Asset, AssetAuthority, AssetLayout, AssetOptions, AssetProfile, Claim,
    Limitation, Meaning, Purpose,
)

SOURCES = Path(__file__).parents[3] / "sources" / "bigg"


class Bigg(Asset):

    options = AssetOptions(
        name="bigg",
        version="unversioned",
        profile=AssetProfile(
            subject="the metabolites of a genome-scale model collection, with the identifiers they link to",
            coverage=(
                "one row per metabolite with the systems it links to, each link "
                "written as a labelled address"
            ),
            authority=AssetAuthority.REFERENCE,
            basis=(
                "a model collection's metabolite table, one row per metabolite with "
                "its identifiers and a packed list of links to other systems"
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
            },
            members={"bigg_metabolites": "metabolites_tsv__bigg_models_metabolites.txt"},
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Read the metabolite the collection names and the other systems it "
                "links to, so a consumer can reach from the collection's identifier to "
                "the chemical systems it records.",
                limitations=(
                    Limitation(
                        "The links are packed into one column as labelled addresses, so "
                        "the graph reads them in a relation and not in the decode."
                    ),
                    Limitation(
                        "The collection also states the models each metabolite appears "
                        "in and its former identifiers; the graph reads neither."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "One row is one metabolite with its identifiers and the systems it "
                    "links to."
                ),
            ),
        ),
    )
