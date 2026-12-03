"""The secondary protein accessions a knowledgebase maps to primaries."""

from pathlib import Path

from ekatlas import (
    Asset, AssetAuthority, AssetLayout, AssetOptions, AssetProfile, Claim,
    Limitation, Meaning, Purpose,
)

SOURCES = Path(__file__).parents[3] / "sources" / "uniprot_sec"


class UniprotSec(Asset):

    options = AssetOptions(
        name="uniprot_sec",
        version="unversioned",
        profile=AssetProfile(
            subject="the secondary protein accessions a knowledgebase maps to primaries",
            coverage=(
                "one row per secondary accession and the primary accession it resolves "
                "to, from the knowledgebase's secondary-accession index"
            ),
            authority=AssetAuthority.PRIMARY,
            basis=(
                "a protein knowledgebase shipped as a fixed-width secondary-accession "
                "index, one row per secondary and primary accession"
            ),
        ),
        layout=AssetLayout(
            kind="csv",
            locator=str(SOURCES),
            format="headered-text",
            properties={
                # The file states one fixed-width pair per line with no tab, so the
                # reader takes the whole line as one column.
                "delimiter": "\t",
                "header": "false",
                # The file opens with a prose preamble and a column header.
                "skip": "31",
                "where": (
                    "regexp_matches(line, '^[A-Za-z0-9]+\\s+[A-Za-z0-9]+')"
                ),
            },
            members={"uniprot_secondary_rows": "url__sec_ac.txt"},
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Read the secondary accessions the knowledgebase maps to primary ones, "
                "one row per pair, so a consumer can resolve a retired accession onto "
                "the entry that now holds its data.",
                limitations=(
                    Limitation(
                        "A secondary accession may resolve to several primary accessions "
                        "when an entry was split, so it supplies one row per primary."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "One row is one secondary accession and one primary accession the "
                    "knowledgebase maps it to."
                ),
            ),
        ),
    )
