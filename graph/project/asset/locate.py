"""The subcellular localization a protein-localization resource states."""

from pathlib import Path

from ekatlas import (
    Asset, AssetAuthority, AssetLayout, AssetOptions, AssetProfile, Claim,
    Limitation, Meaning, Purpose,
)

SOURCES = Path(__file__).parents[3] / "sources" / "locate"


class Locate(Asset):

    options = AssetOptions(
        name="locate",
        version="6",
        profile=AssetProfile(
            subject="the subcellular localizations a protein-localization resource states",
            coverage=(
                "one row per reference of one protein, with the source it cites, the "
                "accession and the location it states"
            ),
            authority=AssetAuthority.PRIMARY,
            basis=(
                "a curated protein-localization resource shipped as one XML document "
                "inside an archive, one reference per protein and source"
            ),
        ),
        layout=AssetLayout(
            kind="xml",
            locator=str(SOURCES),
            format="xml_attributes",
            properties={
                "element": "reference",
                "children": (
                    "pmid=pmid,"
                    "source_name=source/source_name,"
                    "accn=source/accn,"
                    "location=locations/location/tier1,"
                    "goid=locations/location@goid"
                ),
                "member": "LOCATE_human_v6_20081121.xml",
            },
            members={
                "locate_rows": "human__LOCATE_human_v6_20081121.xml.zip"
            },
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Read the localizations the resource states, one row per reference with "
                "the source it cites, the accession and the location, so a consumer can "
                "follow a protein to the compartments a resource places it in.",
                limitations=(
                    Limitation(
                        "The resource states a localization against a reference's own "
                        "identifier; the graph reads the references it cites from UniProt, "
                        "whose accession it can key a molecule by."
                    ),
                    Limitation(
                        "A reference that states several locations supplies one row per "
                        "location the graph reads, in the document's order."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "One row is one reference of one protein, with the source it cites, "
                    "the accession and the location it states."
                ),
            ),
        ),
    )
