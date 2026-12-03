"""The interactors of the rat complexes a complex resource curates."""

from pathlib import Path

from ekatlas import (
    Asset, AssetAuthority, AssetLayout, AssetOptions, AssetProfile, Claim,
    Limitation, Meaning, Purpose,
)

SOURCES = Path(__file__).parents[3] / "sources" / "complex_portal"


class ComplexPortalRat(Asset):

    options = AssetOptions(
        name="complex_portal_rat",
        version="5.4",
        profile=AssetProfile(
            subject="the molecules the rat complexes of a curated complex resource list",
            coverage=(
                "every interactor of every rat complex, with the complex's document, "
                "the interactor's local identifier, its primary accession and organism"
            ),
            authority=AssetAuthority.PRIMARY,
            basis=(
                "a curated complex resource shipped as one PSI-MI XML document per "
                "complex; the graph reads the rat documents' interactor elements"
            ),
        ),
        layout=AssetLayout(
            kind="xml",
            locator=str(SOURCES),
            format="xml_attributes",
            properties={
                "element": "interactor",
                "attributes": "id",
                "children": (
                    "uniprot=xref/primaryRef@id, taxid=organism@ncbiTaxId"
                ),
                "member": "Rattus_norvegicus/*.xml",
            },
            members={
                "complex_portal_rat_interactor_rows": (
                    "Rattus_norvegicus__Rattus_norvegicus.zip"
                )
            },
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Read the molecules each rat complex lists, one row per interactor with "
                "the complex's document and the interactor's primary accession, so a "
                "consumer can follow a rat complex to the molecules it contains.",
                limitations=(
                    Limitation(
                        "The complex is identified by its document, whose name the "
                        "resource gives the complex."
                    ),
                    Limitation(
                        "The graph reads the interactor's primary reference, which the "
                        "resource states as a UniProt accession."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "One row is one interactor of one rat complex, with the complex's "
                    "document, the interactor's local identifier and its accession."
                ),
            ),
        ),
    )
