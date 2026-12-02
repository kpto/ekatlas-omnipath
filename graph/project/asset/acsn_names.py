"""The entity-name asset of one curated interaction map."""

from pathlib import Path

from ekatlas import (
    Asset, AssetAuthority, AssetLayout, AssetOptions, AssetProfile, Claim,
    Limitation, Meaning, Purpose,
)

SOURCES = Path(__file__).parents[3] / "sources" / "acsn"


class AcsnNames(Asset):

    options = AssetOptions(
        name="acsn_names",
        version="unversioned",
        profile=AssetProfile(
            subject="the entity names a curated interaction map uses and their members",
            coverage=(
                "one line per entity, an entity being a gene or a named family, with "
                "the gene symbols it stands for"
            ),
            authority=AssetAuthority.PRIMARY,
            basis=(
                "the map's name table, one line per entity name with its member gene "
                "symbols"
            ),
        ),
        layout=AssetLayout(
            kind="gmt",
            locator=str(SOURCES),
            format="gmt",
            members={"acsn_names": "names__acsn_names.gmt"},
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Read the entity names the map uses and the genes each stands for, so a "
                "consumer can resolve a name the interaction table states to the molecule "
                "it denotes.",
                limitations=(
                    Limitation(
                        "An entity is a gene or a named family; a family line states the "
                        "members without a relation between them."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "One line is one entity name and the gene symbols it stands for."
                ),
            ),
        ),
    )
