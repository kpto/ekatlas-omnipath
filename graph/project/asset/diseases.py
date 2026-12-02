"""The protein-disease knowledge asset of one integrated resource."""

from pathlib import Path

from ekatlas import (
    Asset, AssetAuthority, AssetLayout, AssetOptions, AssetProfile, Claim,
    Limitation, Meaning, Purpose,
)

SOURCES = Path(__file__).parents[3] / "sources" / "diseases"


class Diseases(Asset):

    options = AssetOptions(
        name="diseases",
        version="unversioned",
        profile=AssetProfile(
            subject="the diseases a gene is stated to be associated with",
            coverage=(
                "one row per gene, disease, evidence source and type, with the score "
                "the resource assigns"
            ),
            authority=AssetAuthority.DERIVED,
            basis=(
                "an integrated knowledge set, one row per protein, disease and the "
                "evidence it rests on"
            ),
        ),
        layout=AssetLayout(
            kind="csv",
            locator=str(SOURCES),
            format="headered-text",
            properties={
                "delimiter": "\t",
                # The file states no header, so the columns are fixed by position.
                "header": "false",
                "all_varchar": "true",
            },
            members={
                "diseases_rows": (
                    "knowledge_filtered__human_disease_knowledge_filtered.tsv"
                )
            },
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Read the gene-disease associations the resource integrates, one row per "
                "gene, disease and evidence, so a consumer can read what a gene is "
                "associated with.",
                limitations=(
                    Limitation(
                        "The resource states a disease identifier and a name; the graph "
                        "carries the name and not the identifier, because the vocabulary "
                        "the identifier belongs to is not one the graph publishes."
                    ),
                    Limitation(
                        "The score is the resource's own and is not carried."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "One row is one gene, disease, evidence source and type the resource "
                    "integrates."
                ),
            ),
        ),
    )
