"""The curated side-effect asset."""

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

SOURCES = Path(__file__).parents[3] / "sources" / "sider"


class Sider(Asset):

    options = AssetOptions(
        name="sider",
        version="unversioned",
        profile=AssetProfile(
            subject="side effects recorded for marketed drugs",
            coverage=(
                "drugs a label resource names and the side effects it records for them, "
                "as preferred terms from a controlled vocabulary"
            ),
            authority=AssetAuthority.DERIVED,
            basis=(
                "a resource assembled from drug labels, one row per drug, concept and "
                "side effect"
            ),
        ),
        layout=AssetLayout(
            kind="csv",
            locator=str(SOURCES),
            format="headered-text",
            properties={
                "delimiter": "\t",
                "header": "false",
                # The file states each effect twice, once as a low-level term and once
                # as the preferred term; the graph reads the preferred terms.
                "where": "concept_type = 'PT'",
            },
            members={"side_effects": "meddra_all__meddra_all_se.tsv.gz"},
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Read the side effects a label resource records for a drug, one row per "
                "drug and preferred term, so a consumer can read what is recorded about "
                "a marketed drug.",
                limitations=(
                    Limitation(
                        "A row is an association the resource assembled from labels; it "
                        "states no frequency, no severity and no mechanism."
                    ),
                    Limitation(
                        "The resource names drugs by PubChem identifier, a system the "
                        "graph's other compound sources do not use, so a drug here does "
                        "not merge with a drug stated by another source."
                    ),
                    Limitation(
                        "The file states each effect as a low-level term and as a "
                        "preferred term; the graph reads the preferred terms only."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "One row is one drug, one concept and one side effect the resource "
                    "records."
                ),
            ),
        ),
    )
