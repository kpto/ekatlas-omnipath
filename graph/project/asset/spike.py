"""The curated protein interaction database asset, read from its XML."""

from pathlib import Path

from ekatlas import (
    Asset, AssetAuthority, AssetLayout, AssetOptions, AssetProfile, Claim,
    Limitation, Meaning, Purpose,
)

SOURCES = Path(__file__).parents[3] / "sources" / "spike"


class Spike(Asset):

    options = AssetOptions(
        name="spike",
        version="unversioned",
        profile=AssetProfile(
            subject="curated protein entries with their gene identifiers",
            coverage="the genes the database defines, with each one's accession, name and gene identifier",
            authority=AssetAuthority.PRIMARY,
            basis="the database's XML, one element per gene",
        ),
        layout=AssetLayout(
            kind="xml",
            locator=str(SOURCES),
            format="xml_attributes",
            properties={
                "element": "Gene",
                "attributes": "spikeAccession,name,id",
                "member": "LatestSpikeDB.xml",
            },
            members={"spike_genes": "url__LatestSpikeDB.xml.zip"},
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Read the genes a curated interaction database defines, one row per gene, "
                "with the database's own accession, its name and its gene identifier, so "
                "a consumer holding any of the three can reach the others.",
                limitations=(
                    Limitation(
                        "The database also states protein interactions as references "
                        "between its own internal identifiers; the graph reads the gene "
                        "entries and not the interactions, because pairing them needs a "
                        "nested read the decoder does not do."
                    ),
                    Limitation(
                        "A gene's aliases, description and cross-references are not read."
                    ),
                ),
            ),
            claims=(Claim("One row is one gene the database defines."),),
        ),
    )
