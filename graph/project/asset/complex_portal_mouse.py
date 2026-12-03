"""The interactors of the mouse complexes a complex resource curates."""

from pathlib import Path

from ekatlas import (
    Asset, AssetAuthority, AssetLayout, AssetOptions, AssetProfile, Claim,
    Limitation, Meaning, Purpose,
)

SOURCES = Path(__file__).parents[3] / "sources" / "complex_portal"


class ComplexPortalMouse(Asset):

    options = AssetOptions(
        name="complex_portal_mouse",
        version="5.4",
        profile=AssetProfile(
            subject="the molecules the mouse complexes of a curated complex resource list",
            coverage=(
                "every interactor of every mouse complex, with the complex's document, "
                "the interactor's local identifier, its primary accession and organism"
            ),
            authority=AssetAuthority.PRIMARY,
            basis=(
                "a curated complex resource shipped as one PSI-MI XML document per "
                "complex; the graph reads the mouse documents' interactor elements"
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
                "member": "Mus_musculus/*.xml",
            },
            members={
                "complex_portal_mouse_interactor_rows": (
                    "Mus_musculus__Mus_musculus.zip"
                )
            },
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Read the molecules each mouse complex lists, one row per interactor "
                "with the complex's document and the interactor's primary accession, so "
                "a consumer can follow a mouse complex to the molecules it contains.",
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
                    "One row is one interactor of one mouse complex, with the complex's "
                    "document, the interactor's local identifier and its accession."
                ),
            ),
        ),
    )
