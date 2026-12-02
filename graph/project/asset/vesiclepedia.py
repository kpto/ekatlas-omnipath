"""The curated vesicle-cargo asset."""

from pathlib import Path

from ekatlas import (
    Asset, AssetAuthority, AssetLayout, AssetOptions, AssetProfile, Claim,
    Limitation, Meaning, Purpose,
)

SOURCES = Path(__file__).parents[3] / "sources" / "vesiclepedia"


class Vesiclepedia(Asset):

    options = AssetOptions(
        name="vesiclepedia",
        version="unversioned",
        profile=AssetProfile(
            subject="the molecules a curated resource reports as cargo of vesicles",
            coverage=(
                "the resource's human cargo rows, one row per gene, kind of content "
                "and experiment"
            ),
            authority=AssetAuthority.PRIMARY,
            basis=(
                "a curated resource, one row per gene and experiment with the kind of "
                "content and the species"
            ),
        ),
        layout=AssetLayout(
            kind="csv",
            locator=str(SOURCES),
            format="headered-text",
            properties={
                "delimiter": "\t",
                "all_varchar": "true",
                "where": "species = 'Homo sapiens'",
            },
            members={"vesicle_cargo": "url_protein__VESICLEPEDIA_PROTEIN_MRNA_DETAILS_4.1.txt"},
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Read the molecules the resource reports as cargo, with the kind of "
                "content and the experiment, so a consumer can read what a gene was "
                "found to carry in a vesicle.",
                limitations=(
                    Limitation(
                        "The resource states the species of each experiment; the graph "
                        "reads the human rows, because the graph's other annotations "
                        "are stated for human genes."
                    ),
                    Limitation(
                        "The file states the study table too, including the kind of vesicle; the "
                        "graph reads the cargo rows and not the study descriptions."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "One row is one substance the resource reports in a vesicle: the "
                    "gene, the kind of content, the species and the experiment."
                ),
            ),
        ),
    )
