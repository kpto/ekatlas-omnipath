"""The directed signalling relations a cell-signalling map states."""

from pathlib import Path

from ekatlas import (
    Asset, AssetAuthority, AssetLayout, AssetOptions, AssetProfile, Claim,
    Limitation, Meaning, Purpose,
)

SOURCES = Path(__file__).parents[3] / "sources" / "ca1"


class Ca1(Asset):

    options = AssetOptions(
        name="ca1",
        version="unversioned",
        profile=AssetProfile(
            subject="the directed signalling relations a cell-signalling map states",
            coverage=(
                "one row per relation, with each partner's name and accessions, the "
                "effect and the kind of interaction, from the map's relation table"
            ),
            authority=AssetAuthority.PRIMARY,
            basis=(
                "a curated cell-signalling map shipped inside an archive, one relation "
                "table with one row per stated relation"
            ),
        ),
        layout=AssetLayout(
            kind="csv",
            locator=str(SOURCES),
            format="headered-text",
            properties={
                "member": "S1.txt",
                "delimiter": " ",
                # The file states no positions for its columns in the header, so the
                # declared fields are fixed by their position on each row.
                "header": "false",
                "skip": "1",
                "auto_detect": "false",
                "ignore_errors": "true",
                "where": "effects IN ('+', '-', '_', '0')",
            },
            members={
                "ca1_interaction_rows": (
                    "url_rescued__maayan2005_som_external_files.zip"
                )
            },
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Read the directed relations the map states, one row per relation with "
                "each partner's name and accessions, the effect and the kind, so a "
                "consumer can follow what the map says acts on what.",
                limitations=(
                    Limitation(
                        "The map states a relation in its own layout; the graph reads "
                        "the effect and the partners' accessions and leaves the function, "
                        "location and citation."
                    ),
                    Limitation(
                        "A relation whose human accession the map leaves blank is not "
                        "read by the relation."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "One row is one relation the map states, with each partner's name "
                    "and accessions and the effect."
                ),
            ),
        ),
    )
