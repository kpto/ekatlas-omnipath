"""The curated missense-variant asset."""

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

SOURCES = Path(__file__).parents[3] / "sources" / "humsavar"


class Humsavar(Asset):

    options = AssetOptions(
        name="humsavar",
        version="unversioned",
        profile=AssetProfile(
            subject="missense variants annotated in a curated protein knowledge base",
            coverage=(
                "the resource's human missense variants, one line per variant with the "
                "protein, its accession, the amino-acid change and the variant class"
            ),
            authority=AssetAuthority.PRIMARY,
            basis=(
                "a flat file of one annotation block per variant, with a fixed column "
                "layout stated by a header block"
            ),
        ),
        layout=AssetLayout(
            kind="csv",
            locator=str(SOURCES),
            format="headered-text",
            properties={
                # The file states its columns by position under a prose header, and
                # neither the reader's sniffer nor a delimiter can separate the free
                # text of a disease name, so the file is read as lines and a relation
                # states the fields.
                "delimiter": ",",
                "header": "false",
                "skip": "44",
                "auto_detect": "false",
                "strict_mode": "false",
                "ignore_errors": "true",
                # The file ends with its licence, which states none of the fields.
                "where": "regexp_matches(line, '^\\S+\\s+\\S+\\s+VAR_[0-9]+')",
            },
            members={"humsavar_lines": "url__humsavar.txt"},
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Read the missense variants the resource annotates, one row per "
                "variant, so a consumer can read which amino-acid changes are recorded "
                "for a protein and how the resource classifies them.",
                limitations=(
                    Limitation(
                        "The file states the disease name as free text spanning a "
                        "variable number of columns; the graph reads the variant and "
                        "not the disease."
                    ),
                    Limitation(
                        "A variant class is the resource's own code and is kept as the "
                        "row states it."
                    ),
                    Limitation(
                        "A variant the file repeats under two diseases with the same "
                        "class supplies one annotation, because the graph does not read "
                        "the disease."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "One row is one missense variant: the protein, its accession, the "
                    "variant's identifier, the amino-acid change, the class and the "
                    "reference variant identifier."
                ),
            ),
        ),
    )
