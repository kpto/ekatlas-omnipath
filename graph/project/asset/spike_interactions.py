"""The curated interaction asset, read from its XML with child references."""

from pathlib import Path

from ekatlas import (
    Asset, AssetAuthority, AssetLayout, AssetOptions, AssetProfile, Claim,
    Limitation, Meaning, Purpose,
)

SOURCES = Path(__file__).parents[3] / "sources" / "spike"


class SpikeInteractions(Asset):

    options = AssetOptions(
        name="spike_interactions",
        version="unversioned",
        profile=AssetProfile(
            subject="curated protein interactions between gene entries",
            coverage="the interactions the database states, with the two gene references it records for each",
            authority=AssetAuthority.PRIMARY,
            basis="the database's XML, one element per interaction with two child references",
        ),
        layout=AssetLayout(
            kind="xml",
            locator=str(SOURCES),
            format="xml_attributes",
            properties={
                "element": "Interaction",
                "attributes": "spikeAccession,id",
                "children": "ProteinA:ref,ProteinB:ref",
                "member": "LatestSpikeDB.xml",
            },
            members={"spike_interactions": "url__LatestSpikeDB.xml.zip"},
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Read the interactions the database states, one row per interaction with "
                "the two gene references it records, so the interaction layer can count a "
                "resource whose pairs are stated as references.",
                limitations=(
                    Limitation(
                        "A row states two references and no direction; the graph reads "
                        "the pair."
                    ),
                    Limitation(
                        "The references name gene entries the database defines; the graph "
                        "resolves them through those entries' own identifiers and names."
                    ),
                ),
            ),
            claims=(Claim("One row is one interaction and the two genes it relates."),),
        ),
    )
