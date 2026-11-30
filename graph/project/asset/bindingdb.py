"""The binding database's polymer-to-accession mapping asset."""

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

SOURCES = Path(__file__).parents[3] / "sources" / "bindingdb"


class BindingDb(Asset):

    options = AssetOptions(
        name="bindingdb",
        version="unversioned",
        profile=AssetProfile(
            subject="protein polymers and the accessions they correspond to",
            coverage=(
                "the resource's own polymer identifiers and the UniProt accession "
                "each one names, where it names one"
            ),
            authority=AssetAuthority.REFERENCE,
            basis="a cross-reference table, one row per polymer identifier",
        ),
        layout=AssetLayout(
            kind="csv",
            locator=str(SOURCES),
            format="headered-text",
            properties={
                "delimiter": "\t",
                # The table states a polymer for every entity it holds, including
                # ones it does not map to an accession; the graph reads the mapped
                # rows.
                "where": "uniprot IS NOT NULL AND uniprot <> ''",
            },
            members={"polymers": "mapping_UniProt__BindingDB_UniProt.txt"},
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Read which accession the resource's own polymer identifier names, so "
                "a consumer holding either can reach the other.",
                limitations=(
                    Limitation(
                        "The table is a cross-reference, not a claim about the protein; "
                        "it states no binding and no measurement."
                    ),
                    Limitation(
                        "The resource states a polymer for entities it does not map to "
                        "an accession; the graph reads the mapped rows only."
                    ),
                ),
            ),
            claims=(
                Claim("One row is one polymer identifier and the accession it names."),
            ),
        ),
    )
