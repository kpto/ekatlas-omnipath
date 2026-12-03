"""The catalyses a phosphosite resource's OWL export states."""

from pathlib import Path

from ekatlas import (
    Asset, AssetAuthority, AssetLayout, AssetOptions, AssetProfile, Claim,
    Limitation, Meaning, Purpose,
)

SOURCES = Path(__file__).parents[3] / "sources" / "psite_bp"


class PhosphositeCatalysis(Asset):

    options = AssetOptions(
        name="phosphosite_catalysis",
        version="unversioned",
        profile=AssetProfile(
            subject="the catalyses a phosphosite resource states in its OWL export",
            coverage=(
                "every catalysis element, with the controlling and controlled "
                "molecules it names by reference"
            ),
            authority=AssetAuthority.PRIMARY,
            basis=(
                "a phosphosite resource shipped as a BioPAX OWL export; the graph "
                "reads the catalysis elements, one per enzyme-substrate relation"
            ),
        ),
        layout=AssetLayout(
            kind="xml",
            locator=str(SOURCES),
            format="xml_attributes",
            properties={
                "element": "Catalysis",
                "attributes": "ID",
                "children": (
                    "controller_ref=controller@resource,"
                    "controller_inline=controller/Protein@ID,"
                    "substrate_ref=controlled/BiochemicalReaction/left@resource,"
                    "substrate_inline=controlled/BiochemicalReaction/left/Protein@ID"
                ),
            },
            members={
                "phosphosite_catalysis_rows": "url__Kinase_substrates.owl.gz"
            },
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Read the catalyses the export states, one row per enzyme-substrate "
                "relation, naming the controlling and controlled molecules by the "
                "export's own references, so a consumer can follow which enzyme acts "
                "on which molecule.",
                limitations=(
                    Limitation(
                        "The export names each molecule by a reference, sometimes inline "
                        "and sometimes to a shared definition; the graph reads both and "
                        "resolves them in a relation."
                    ),
                    Limitation(
                        "The graph reads the enzyme and the substrate and leaves the "
                        "modification, its evidence and its citations."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "One row is one catalysis element, with the identifiers of the "
                    "controlling and controlled molecules."
                ),
            ),
        ),
    )
