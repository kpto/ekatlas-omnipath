"""The metabolite-sensor pair asset."""

from pathlib import Path

from ekatlas import (
    Asset, AssetAuthority, AssetLayout, AssetOptions, AssetProfile, Claim,
    Limitation, Meaning, Purpose,
)

SOURCES = Path(__file__).parents[3] / "sources" / "metachatdb"


class Metachatdb(Asset):

    options = AssetOptions(
        name="metachatdb",
        version="unversioned",
        profile=AssetProfile(
            subject="metabolites and the proteins that sense them",
            coverage="human genes, the metabolite each senses, and the evidence the resource records",
            authority=AssetAuthority.DERIVED,
            basis="a curated resource, one row per gene and metabolite",
        ),
        layout=AssetLayout(
            kind="csv",
            locator=str(SOURCES),
            format="headered-text",
            properties={"delimiter": "\t"},
            members={"metabolite_sensors": "download__MetaChatDB_human.tsv"},
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Read the metabolite-sensor pairs a curated resource states, one row per "
                "gene and metabolite, so a consumer can read which small molecules a "
                "protein is recorded to sense.",
                limitations=(
                    Limitation(
                        "A row is an association the resource assembled from evidence; it "
                        "states no affinity and no condition."
                    ),
                    Limitation(
                        "The metabolite is named by its database identifier and its name; "
                        "the graph reads both and keys the metabolite in that system."
                    ),
                ),
            ),
            claims=(Claim("One row is one gene and the metabolite it senses."),),
        ),
    )
