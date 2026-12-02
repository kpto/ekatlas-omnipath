"""The interactors the pathway export states, read from its PSI-MI elements."""

from pathlib import Path

from ekatlas import (
    Asset, AssetAuthority, AssetLayout, AssetOptions, AssetProfile, Claim,
    Limitation, Meaning, Purpose,
)

SOURCES = Path(__file__).parents[3] / "sources" / "netpath_psimi"


class NetPathInteractors(Asset):

    options = AssetOptions(
        name="netpath_psimi_interactors",
        version="unversioned",
        profile=AssetProfile(
            subject="the molecules a pathway database names in its PSI-MI export",
            coverage=(
                "every interactor element of every entry, with the identifier the "
                "entry assigns it, the name it states, the reference it gives and "
                "the organism it states"
            ),
            authority=AssetAuthority.PRIMARY,
            basis=(
                "the database's PSI-MI level 2.5 XML, one interactor element per "
                "molecule with its cross-references"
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
                    "short_label=names/shortLabel,"
                    "primary_db=xref/primaryRef@db,"
                    "primary_id=xref/primaryRef@id,"
                    "taxid=organism@ncbiTaxId"
                ),
                # The entry an interactor sits in: the export's identifiers are
                # local to it, so a reader must know which entry a row is from.
                "context": "entry",
                # The archive holds one level 2.5 document per pathway.
                "member": "PSI-MI/*.xml",
            },
            members={"netpath_interactor_rows": "url__NetPath_PSI-MI.zip"},
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Read the molecules the export names in each pathway entry, with the "
                "identifier the entry assigns, the name it states and the organism, "
                "so a consumer can follow a pathway's proteins through the "
                "cross-references the export gives them.",
                limitations=(
                    Limitation(
                        "The identifier the export assigns an interactor is local to "
                        "its entry; the entry is stated so two entries' identifiers do "
                        "not collide."
                    ),
                    Limitation(
                        "The export states one organism per interactor and mixes "
                        "organisms within a pathway; the graph reads the organism as "
                        "stated and does not re-map it."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "One row is one interactor element of one pathway entry, with the "
                    "organism and reference the export states."
                ),
            ),
        ),
    )
