"""The curated post-translational modification asset."""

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

SOURCES = Path(__file__).parents[3] / "sources" / "iptmnet"


class Iptmnet(Asset):

    options = AssetOptions(
        name="iptmnet",
        version="unversioned",
        profile=AssetProfile(
            subject="post-translational modification sites on proteins",
            coverage=(
                "the resource's human modification sites, one row per site with the "
                "protein, the residue, the kind of modification, the collected source "
                "and the publication"
            ),
            authority=AssetAuthority.DERIVED,
            basis=(
                "a resource that collects modification sites from several databases, "
                "one row per site with its protein, residue and attributed source"
            ),
        ),
        layout=AssetLayout(
            kind="csv",
            locator=str(SOURCES),
            format="headered-text",
            properties={
                "delimiter": "\t",
                "header": "false",
                "all_varchar": "true",
                "where": "organism = 'Homo sapiens (Human)' AND residue <> ''",
            },
            members={"iptmnet_sites": "ptms__ptm.txt"},
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Read the modification sites the resource states for human proteins, "
                "so a consumer can read where a protein is reported to be modified "
                "and by which kind of modification.",
                limitations=(
                    Limitation(
                        "The resource also states the modifying enzyme as a protein "
                        "ontology term on a minority of rows; the graph holds no map "
                        "from that vocabulary, so it does not read the enzyme."
                    ),
                    Limitation(
                        "The resource states sites in several organisms; the graph "
                        "reads the human ones, because a residue position belongs to "
                        "one protein sequence."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "One row is one protein, residue, modification kind, collected "
                    "source and publication."
                ),
            ),
        ),
    )
