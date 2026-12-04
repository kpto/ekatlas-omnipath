"""A protein authority's deleted accessions and species lists."""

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

SOURCES = Path(__file__).parents[3] / "sources" / "uniprot_basic"


class UniprotBasic(Asset):

    options = AssetOptions(
        name="uniprot_basic",
        version="unversioned",
        profile=AssetProfile(
            subject="a protein authority's deleted accessions and species lists",
            coverage=(
                "the accession numbers the authority deleted, and its organism "
                "identification codes, with no mapping from a deleted accession to a "
                "current one"
            ),
            authority=AssetAuthority.REFERENCE,
            basis="the authority's own deletion and species listings",
        ),
        layout=AssetLayout(kind="csv", locator=str(SOURCES)),
        meaning=Meaning(
            purpose=Purpose(
                "Inspect the protein authority's deletion listings, so the graph "
                "records what they state: the accession numbers it has deleted and its "
                "organism codes, neither of which is a relation the graph asserts.",
                limitations=(
                    Limitation(
                        "A deleted accession is listed with no replacement, so the graph "
                        "cannot state an identity from it; the species list states "
                        "organism codes and not a molecule."
                    ),
                    Limitation(
                        "The listing holds more than a billion bytes of deleted "
                        "accessions; the graph reads what it states and declares no "
                        "relation."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "The listing names deleted accessions and organism codes, with no "
                    "mapping from a deleted accession to a current one."
                ),
            ),
        ),
    )
