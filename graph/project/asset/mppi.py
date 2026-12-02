"""The mammalian physical interactions of one database, in PSI-MI level 1."""

from pathlib import Path

from ekatlas import (
    Asset, AssetAuthority, AssetLayout, AssetOptions, AssetProfile, Claim,
    Limitation, Meaning, Purpose,
)

SOURCES = Path(__file__).parents[3] / "sources" / "mppi"


class Mppi(Asset):

    options = AssetOptions(
        name="mppi",
        version="unversioned",
        profile=AssetProfile(
            subject="the mammalian protein interactions one database records",
            coverage=(
                "every interaction element, with its two participants' Swiss-Prot "
                "identifiers, its detection method and its reference"
            ),
            authority=AssetAuthority.PRIMARY,
            basis=(
                "the database's PSI-MI level 1 XML, where each interaction states its "
                "participants inline with their cross-references"
            ),
        ),
        layout=AssetLayout(
            kind="xml",
            locator=str(SOURCES),
            format="xml_attributes",
            properties={
                "element": "interaction",
                "children": (
                    "pmid=experimentList/experimentDescription/bibref/xref/primaryRef@id,"
                    "method_id=experimentList/experimentDescription/interactionDetection/xref/primaryRef@id,"
                    "method_label=experimentList/experimentDescription/interactionDetection/names/shortLabel,"
                    "acc_1=participantList/proteinParticipant[1]/proteinInteractor/xref/primaryRef@id,"
                    "db_1=participantList/proteinParticipant[1]/proteinInteractor/xref/primaryRef@db,"
                    "tax_1=participantList/proteinParticipant[1]/proteinInteractor/organism@ncbiTaxId,"
                    "acc_2=participantList/proteinParticipant[2]/proteinInteractor/xref/primaryRef@id,"
                    "db_2=participantList/proteinParticipant[2]/proteinInteractor/xref/primaryRef@db,"
                    "tax_2=participantList/proteinParticipant[2]/proteinInteractor/organism@ncbiTaxId"
                ),
            },
            members={"mppi_rows": "url_rescued__mppi.gz"},
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Read the physical interactions the database records, one row per "
                "interaction with the two participants' Swiss-Prot identifiers, the "
                "detection method and the reference, so a consumer can follow what two "
                "proteins were shown to bind.",
                limitations=(
                    Limitation(
                        "The participants' names are not gene symbols and the graph does "
                        "not read them; the molecules are keyed by the cross-reference "
                        "the database states."
                    ),
                    Limitation(
                        "The database records interactions for several mammals; the "
                        "cross-reference is keyed as stated, so its organism is the one "
                        "the accession belongs to."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "One row is one interaction element, with the two participants, the "
                    "method and the reference it states."
                ),
            ),
        ),
    )
