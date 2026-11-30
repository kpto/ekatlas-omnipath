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

SOURCES = Path(__file__).parents[3] / "sources" / "intact"


class Intact(Asset):

    options = AssetOptions(
        name="intact",
        version="unversioned",
        profile=AssetProfile(
            subject="binary physical interactions between molecules",
            coverage=(
                "curated physical interactions whose two participants are human, one "
                "row per record, with method, publication and each participant's "
                "aliases"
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
                "member": "intact.txt",
                # The archive holds every organism and 1.8 million records; the
                # graph reads the rows whose two participants are human, and skips
                # the few rows that state more than one accession per participant
                # because a pair record carries one key per side.
                "where": (
                    "taxid_interactor_a LIKE 'taxid:9606%' AND "
                    "taxid_interactor_b LIKE 'taxid:9606%' AND "
                    "id_s_interactor_a NOT LIKE '%|%' AND "
                    "id_s_interactor_b NOT LIKE '%|%'"
                ),
            },
            members={"intact_interactions": "mitab__intact.zip"},
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Read the human physical interactions a curated resource states, one "
                "row per record, so the interaction layer can count the resource and "
                "the identity relation can read the gene names its rows state.",
                limitations=(
                    Limitation(
                        "A row states a pair, a detection method and a publication; the "
                        "graph reads one pair record per stated pair, so the method and "
                        "the reference are not carried."
                    ),
                    Limitation(
                        "The archive also holds records the curators marked negative; "
                        "the graph reads the positive table only."
                    ),
                    Limitation(
                        "The graph reads the human slice only: the archive covers every "
                        "organism, and a non-human row is not read."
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
