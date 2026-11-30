"""The curated physical interaction asset in the standard exchange format."""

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

SOURCES = Path(__file__).parents[3] / "sources" / "dip"


class Dip(Asset):

    options = AssetOptions(
        name="dip",
        version="unversioned",
        profile=AssetProfile(
            subject="curated physical interactions between proteins",
            coverage=(
                "human protein pairs a curated resource records, with each "
                "participant's identifiers, method and publication"
            ),
            authority=AssetAuthority.PRIMARY,
            basis=(
                "a curated interaction resource in the standard exchange format, one "
                "row per interaction record"
            ),
        ),
        layout=AssetLayout(
            kind="csv",
            locator=str(SOURCES),
            format="mitab",
            properties={
                "delimiter": "\t",
                "compression": "gzip",
                # The file quotes nothing; the reader's sniffer rejects one of its
                # identifier values unless quoting is declared absent.
                "quote": "none",
                "escape": "none",
                # The header states one field fewer than the rows; padding keeps the
                # reader from mistaking the first data row for the header.
                "null_padding": "true",
                # The file states a list of identifiers per participant, so an
                # accession is one entry in that list; the graph reads the rows
                # whose two participants each state one, and whose taxa are human.
                "where": (
                    "taxid_interactor_a LIKE 'taxid:9606%' AND "
                    "taxid_interactor_b LIKE 'taxid:9606%' AND "
                    "id_interactor_a LIKE '%uniprotkb:%' AND "
                    "id_interactor_b LIKE '%uniprotkb:%'"
                ),
            },
            members={"dip_interactions": "url__File.cgi"},
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Read the human protein interactions a curated resource records, one "
                "row per record, so the interaction layer can count the resource and "
                "the identity relation can read the resource's own identifier beside "
                "the accession.",
                limitations=(
                    Limitation(
                        "A row states a pair, a detection method and a publication; the "
                        "graph reads one pair record per stated pair, so the method and "
                        "the reference are not carried."
                    ),
                    Limitation(
                        "The file names gene products by a list of identifiers and "
                        "states no gene name, so the graph reads the accession in that "
                        "list and cannot resolve a participant onto a symbol."
                    ),
                    Limitation(
                        "The file mixes organisms; the graph reads the rows whose two "
                        "participants are human, and a cross-species row is not read."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "One row is one interaction record the resource curates, with the "
                    "method and publication it records."
                ),
            ),
        ),
    )
