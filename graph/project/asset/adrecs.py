"""The adverse-reaction asset of one curated drug resource."""

from pathlib import Path

from ekatlas import (
    Asset, AssetAuthority, AssetLayout, AssetOptions, AssetProfile, Claim,
    Limitation, Meaning, Purpose,
)

SOURCES = Path(__file__).parents[3] / "sources" / "adrecs"


class Adrecs(Asset):

    options = AssetOptions(
        name="adrecs",
        version="unversioned",
        profile=AssetProfile(
            subject="the adverse reactions a curated resource records for a drug",
            coverage=(
                "one row per drug and adverse-reaction term the resource records"
            ),
            authority=AssetAuthority.PRIMARY,
            basis=(
                "a curated adverse-reaction resource, one row per drug and reaction "
                "term with both identifiers"
            ),
        ),
        layout=AssetLayout(
            kind="csv",
            locator=str(SOURCES),
            format="headered-text",
            properties={"delimiter": "\t", "all_varchar": "true"},
            members={"adrecs_drug_adr": "adrecs_drugs__Drug_ADR.txt.gz"},
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Read the adverse reactions the resource records for a drug, one row "
                "per drug and term, so a consumer can read what reactions a drug is "
                "recorded with.",
                limitations=(
                    Limitation(
                        "The resource records the pair and the term's name; the graph "
                        "reads the pair and leaves the reaction vocabulary, which it "
                        "does not publish."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "One row is one drug and one adverse-reaction term the resource "
                    "records."
                ),
            ),
        ),
    )
