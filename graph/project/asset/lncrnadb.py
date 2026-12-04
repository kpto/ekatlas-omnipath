"""The long-non-coding-RNA associations a curated database records."""

from pathlib import Path

from ekatlas import (
    Asset,
    AssetAuthority,
    AssetLayout,
    AssetOptions,
    AssetProfile,
    Claim,
    Limitation,
    Meaning,
    Purpose,
)

SOURCES = Path(__file__).parents[3] / "sources" / "lncrnadb"


class Lncrnadb(Asset):

    options = AssetOptions(
        name="lncrnadb",
        version="unversioned",
        profile=AssetProfile(
            subject="the long-non-coding-RNA associations a curated database records",
            coverage=(
                "one row per entry of the database, with the long non-coding RNA, its "
                "organism, and the component and free-text association it states"
            ),
            authority=AssetAuthority.PRIMARY,
            basis=(
                "a curated database shipped as one XML document, one element per long "
                "non-coding RNA"
            ),
        ),
        layout=AssetLayout(
            kind="xml",
            locator=str(SOURCES),
            format="xml_attributes",
            properties={
                "element": "Results",
                "attributes": "id",
                "children": (
                    "lncrna=nomenclature/Name,"
                    "alias=nomenclature/Alias,"
                    "biotype=nomenclature/Biotype,"
                    "species=species/Entry@Species,"
                    "component_type=association/association[1]/ComponentType,"
                    "component=association/association[1]/ComponentID,"
                    "description=association/association[1]/description,"
                    "pubmed=association/association[1]/pubmedID"
                ),
            },
            members={
                "lncrnadb_associations": "url_rescued__lncrnadb_association.xml"
            },
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Read the associations a curated database records, one row per long "
                "non-coding RNA, with the component it associates and the free-text "
                "statement, so a consumer can follow which partners a database "
                "associates with an RNA.",
                limitations=(
                    Limitation(
                        "The database records associations across organisms; the graph "
                        "reads the human rows, because a symbol alone does not state its "
                        "organism."
                    ),
                    Limitation(
                        "An entry may state several associations; the graph reads the "
                        "first of them, because the decoder reads one element per entry "
                        "and not each nested association."
                    ),
                    Limitation(
                        "The component is the name the database writes and is carried "
                        "as stated, not resolved onto a molecule."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "One element is one long non-coding RNA, with its organism and the "
                    "first association the database states for it."
                ),
            ),
        ),
    )
