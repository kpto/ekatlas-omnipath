"""The identifier-mapping asset of one protein-identifier authority."""

from pathlib import Path

from ekatlas import (
    Asset, AssetAuthority, AssetLayout, AssetOptions, AssetProfile, Claim,
    Limitation, Meaning, Purpose,
)

SOURCES = Path(__file__).parents[3] / "sources" / "ipi"


class Ipi(Asset):

    options = AssetOptions(
        name="ipi",
        version="unversioned",
        profile=AssetProfile(
            subject="the cross-reference between an interaction-partner identifier and a UniProt accession",
            coverage=(
                "one row per identifier the authority maps to a UniProt accession"
            ),
            authority=AssetAuthority.REFERENCE,
            basis=(
                "an identifier authority's mapping file, one row per identifier and "
                "the accession it resolves to"
            ),
        ),
        layout=AssetLayout(
            kind="csv",
            locator=str(SOURCES),
            format="headered-text",
            properties={"delimiter": ",", "all_varchar": "true"},
            members={"ipi_mapping": "download__ipi_uniprot_mapping.csv"},
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Read the authority's cross-reference, one row per identifier and its "
                "accession, so a consumer can resolve a molecule key onto the accession "
                "system the graph's other sources use.",
                limitations=(
                    Limitation(
                        "The mapping states identity of a deprecated identifier system "
                        "and a current accession; the graph reads the pair and nothing "
                        "else."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "One row is one identifier and the accession the authority maps it "
                    "to."
                ),
            ),
        ),
    )
