"""The protein references a phosphosite resource's OWL export states."""

from pathlib import Path

from ekatlas import (
    Asset, AssetAuthority, AssetLayout, AssetOptions, AssetProfile, Claim,
    Limitation, Meaning, Purpose,
)

SOURCES = Path(__file__).parents[3] / "sources" / "psite_bp"


class PhosphositeReferences(Asset):

    options = AssetOptions(
        name="phosphosite_references",
        version="unversioned",
        profile=AssetProfile(
            subject="the protein references a phosphosite resource states in its OWL export",
            coverage=(
                "every protein reference element, with its local identifier and the "
                "accession it states"
            ),
            authority=AssetAuthority.PRIMARY,
            basis=(
                "a phosphosite resource shipped as a BioPAX OWL export; the graph "
                "reads the protein-reference elements, one per molecule it names"
            ),
        ),
        layout=AssetLayout(
            kind="xml",
            locator=str(SOURCES),
            format="xml_attributes",
            properties={
                "element": "ProteinReference",
                "attributes": "ID",
                "children": "uniprot=xref/UnificationXref/id",
            },
            members={
                "phosphosite_reference_rows": "url__Kinase_substrates.owl.gz"
            },
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Read the protein references the export states, one row per reference "
                "with its local identifier and the accession it gives, so a reference a "
                "catalysis names can be resolved onto a molecule.",
                limitations=(
                    Limitation(
                        "The export states a reference both where it is defined and "
                        "where it is repeated, so a reference the export repeats supplies "
                        "several rows with the same value."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "One row is one protein-reference element, with its local identifier "
                    "and the accession it states."
                ),
            ),
        ),
    )
