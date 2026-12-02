"""The curated mammalian interaction asset in the standard exchange format."""

from pathlib import Path

from ekatlas import (
    Asset, AssetAuthority, AssetLayout, AssetOptions, AssetProfile, Claim,
    Limitation, Meaning, Purpose,
)

SOURCES = Path(__file__).parents[3] / "sources" / "domino"


class Domino(Asset):

    options = AssetOptions(
        name="domino",
        version="unversioned",
        profile=AssetProfile(
            subject="curated physical interactions between proteins",
            coverage=(
                "curated interactions whose two participants are human, one row per "
                "record, with each participant's identifier and taxon"
            ),
            authority=AssetAuthority.PRIMARY,
            basis=(
                "a curated interaction resource in the standard exchange format, one "
                "row per interaction record with its participants' cross-references"
            ),
        ),
        layout=AssetLayout(
            kind="csv",
            locator=str(SOURCES),
            format="mitab",
            properties={
                "delimiter": "\t",
                "all_varchar": "true",
                # The rows state a varying number of columns and carry quotes the
                # sniffer cannot resolve, so strict mode is off and short rows padded.
                "strict_mode": "false",
                "null_padding": "true",
                # The file mixes organisms and states a participant from chemical
                # synthesis; the graph reads the rows whose two participants are human.
                "where": (
                    "taxid_interactor_a LIKE 'taxid:9606%' AND "
                    "taxid_interactor_b LIKE 'taxid:9606%'"
                ),
            },
            members={
                "domino_interactions": (
                    "rescued__domino_2009-10-22-full-binary.mitab26.gz"
                )
            },
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Read the human physical interactions the resource curates, one row per "
                "record, with each participant's identifier and taxon, so the "
                "interaction layer can count the resource.",
                limitations=(
                    Limitation(
                        "The resource states a pair, a detection method and a "
                        "publication; the graph reads the pair and the source and not the "
                        "method or the reference."
                    ),
                    Limitation(
                        "The graph reads the human slice only; a row with a non-human or "
                        "a chemical participant is not read."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "One row is one interaction record the resource curates, with the two "
                    "participants it names."
                ),
            ),
        ),
    )
