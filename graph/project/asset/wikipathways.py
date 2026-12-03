"""The gene membership a pathway resource states."""

from pathlib import Path

from ekatlas import (
    Asset, AssetAuthority, AssetLayout, AssetOptions, AssetProfile, Claim,
    Limitation, Meaning, Purpose,
)

SOURCES = Path(__file__).parents[3] / "sources" / "wikipathways"


class Wikipathways(Asset):

    options = AssetOptions(
        name="wikipathways",
        version="20261110",
        profile=AssetProfile(
            subject="the gene membership a pathway resource states",
            coverage=(
                "one row per pathway and the gene the pathway's description names, "
                "with the pathway's title"
            ),
            authority=AssetAuthority.PRIMARY,
            basis=(
                "a pathway resource shipped as one RDF document per pathway inside "
                "an archive, each naming its members as uniform resource identifiers"
            ),
        ),
        layout=AssetLayout(
            kind="rdf",
            locator=str(SOURCES),
            format="rdf_members",
            properties={
                "suffix": ".ttl",
                "member_pattern": "identifiers\\.org/ncbigene/(\\d+)",
                "name_pattern": "dc:title\\s+\"([^\"]*)\"",
            },
            members={
                "wikipathways_members": "rdf__wikipathways-20261110-rdf-wp.zip"
            },
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Read the gene membership the resource states, one row per pathway "
                "and gene, so a consumer can follow a pathway to the genes it names.",
                limitations=(
                    Limitation(
                        "The document states each entity and its relationships in "
                        "RDF; the graph reads the gene identifiers the pathway's "
                        "description names and the pathway's title, and leaves the "
                        "interactions, the other member kinds and the other fields."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "One row is one pathway and one gene identifier the pathway's "
                    "document states."
                ),
            ),
        ),
    )
