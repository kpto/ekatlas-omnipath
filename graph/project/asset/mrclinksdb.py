"""The metabolite-protein link asset of one curated resource."""

from pathlib import Path

from ekatlas import (
    Asset, AssetAuthority, AssetLayout, AssetOptions, AssetProfile, Claim,
    Limitation, Meaning, Purpose,
)

SOURCES = Path(__file__).parents[3] / "sources" / "mrclinksdb"


class Mrclinksdb(Asset):

    options = AssetOptions(
        name="mrclinksdb",
        version="unversioned",
        profile=AssetProfile(
            subject="the links a curated resource records between a metabolite and a protein",
            coverage=(
                "one row per human or mouse metabolite and the receptor it is reported "
                "to bind, and one row per metabolite and the transporter it is reported "
                "to use"
            ),
            authority=AssetAuthority.PRIMARY,
            basis=(
                "a curated metabolite-protein resource, one row per metabolite and "
                "protein with the identifiers of both sides"
            ),
        ),
        layout=AssetLayout(
            kind="csv",
            locator=str(SOURCES),
            format="headered-text",
            properties={"delimiter": "\t", "all_varchar": "true"},
            members={
                "mrclinksdb_interactions": (
                    "mrclinksdb_human_interactions.txt__Homo_20sapiens_20metabolite_"
                    "20L-R_20interaction.txt"
                ),
                "mrclinksdb_transporters": (
                    "mrclinksdb_human_transporters.txt__Homo_20sapiens_20transporter_"
                    "20protein.txt"
                ),
                "mrclinksdb_mouse_interactions": (
                    "mrclinksdb_mouse_interactions.txt__Mus_20musculus_20metabolite_"
                    "20L-R_20interaction.txt"
                ),
                "mrclinksdb_mouse_transporters": (
                    "mrclinksdb_mouse_transporters.txt__Mus_20musculus_20transporter_"
                    "20protein.txt"
                ),
            },
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Read the links a curated resource records between a metabolite and a "
                "protein, one row per pair, so a consumer can follow a metabolite to "
                "the proteins it is reported to bind.",
                limitations=(
                    Limitation(
                        "The resource records two kinds of link - a receptor it binds "
                        "and a transporter it uses - in files for each organism; the "
                        "graph reads the human and mouse files and states the pair."
                    ),
                    Limitation(
                        "A metabolite is keyed by the resource's metabolite identifier "
                        "and a protein by its accession, so the pair runs between two "
                        "systems."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "One row is one metabolite and the protein the resource links it to."
                ),
            ),
        ),
    )
