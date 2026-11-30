"""The protein family entry asset, read from the XML."""

from pathlib import Path

from ekatlas import (
    Asset, AssetAuthority, AssetLayout, AssetOptions, AssetProfile, Claim,
    Limitation, Meaning, Purpose,
)

SOURCES = Path(__file__).parents[3] / "sources" / "interpro"


class InterproEntries(Asset):

    options = AssetOptions(
        name="interpro_entries",
        version="unversioned",
        profile=AssetProfile(
            subject="the controlled vocabulary of protein families and domains",
            coverage="the entries the resource defines, with each entry's short name and kind",
            authority=AssetAuthority.REFERENCE,
            basis="the resource's XML, one element per entry",
        ),
        layout=AssetLayout(
            kind="xml",
            locator=str(SOURCES),
            format="xml_attributes",
            properties={"element": "interpro", "attributes": "id,short_name,type"},
            members={"interpro_entries": "entries__interpro.xml.gz"},
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Read the entries the resource defines, one row per entry, so a consumer "
                "can read what a family identifier means.",
                limitations=(
                    Limitation(
                        "The document states each entry's abstract, references and member "
                        "databases; the graph reads the identifier, name and kind only."
                    ),
                ),
            ),
            claims=(Claim("One row is one entry the resource defines."),),
        ),
    )
