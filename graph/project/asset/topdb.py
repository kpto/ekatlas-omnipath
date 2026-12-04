"""The membrane topology a protein-topology database states."""

from pathlib import Path

from ekatlas import (
    Asset, AssetAuthority, AssetLayout, AssetOptions, AssetProfile, Claim,
    Limitation, Meaning, Purpose,
)

SOURCES = Path(__file__).parents[3] / "sources" / "topdb"


class Topdb(Asset):

    options = AssetOptions(
        name="topdb",
        version="unversioned",
        profile=AssetProfile(
            subject="the membrane topology a protein-topology database states",
            coverage=(
                "one row per entry, with the entry's name and the topology class the "
                "database states for it"
            ),
            authority=AssetAuthority.PRIMARY,
            basis=(
                "a protein-topology database shipped as one XML document, one entry "
                "element per protein with its topology class as an attribute"
            ),
        ),
        layout=AssetLayout(
            kind="xml",
            locator=str(SOURCES),
            format="xml_attributes",
            properties={
                "element": "TOPDB",
                "attributes": "ID,type",
            },
            members={"topdb_entries": "url__topdb_all.xml"},
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Read the topology each entry states, one row per entry with the "
                "entry's name and its topology class, so a consumer can follow a "
                "protein to the membrane topology a database states for it.",
                limitations=(
                    Limitation(
                        "The document states each entry's sequence, regions and "
                        "structures too; the graph reads the entry's name and its "
                        "topology class and leaves the rest."
                    ),
                    Limitation(
                        "The entry states its own name and not an accession; the graph "
                        "keys it by the name, which the knowledgebase's own entry-name "
                        "link resolves to an accession."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "One row is one entry, with the entry's name and the topology "
                    "class the database states."
                ),
            ),
        ),
    )
