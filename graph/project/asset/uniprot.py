"""The enzyme classes a protein knowledgebase states for its entries."""

from pathlib import Path

from ekatlas import (
    Asset, AssetAuthority, AssetLayout, AssetOptions, AssetProfile, Claim,
    Limitation, Meaning, Purpose,
)

SOURCES = Path(__file__).parents[3] / "sources" / "uniprot"


class Uniprot(Asset):

    options = AssetOptions(
        name="uniprot",
        version="unversioned",
        profile=AssetProfile(
            subject="the enzyme classes a protein knowledgebase states for its entries",
            coverage=(
                "one row per entry, with its accession, organism and enzyme class, "
                "from the knowledgebase's entry table"
            ),
            authority=AssetAuthority.PRIMARY,
            basis=(
                "a protein knowledgebase shipped as one delimited entry table, one row "
                "per entry"
            ),
        ),
        layout=AssetLayout(
            kind="csv",
            locator=str(SOURCES),
            format="headered-text",
            properties={
                "delimiter": "\t",
                # The file's name does not state its compression.
                "compression": "gzip",
            },
            members={"uniprot_entry_rows": "uniprotkb_stream__stream"},
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Read the entries the knowledgebase states, one row per entry with its "
                "accession, organism and enzyme class, so a consumer can follow a "
                "protein to the enzyme class the knowledgebase assigns it.",
                limitations=(
                    Limitation(
                        "The knowledgebase states many annotations per entry; the graph "
                        "reads the enzyme class and the organism and leaves the sequence, "
                        "the function text and the cross-references."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "One row is one entry, with its accession, organism and enzyme "
                    "class."
                ),
            ),
        ),
    )
