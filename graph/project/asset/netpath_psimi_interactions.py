"""The interactions the pathway export states, read from its PSI-MI elements."""

from pathlib import Path

from ekatlas import (
    Asset, AssetAuthority, AssetLayout, AssetOptions, AssetProfile, Claim,
    Limitation, Meaning, Purpose,
)

SOURCES = Path(__file__).parents[3] / "sources" / "netpath_psimi"


class NetPathInteractions(Asset):

    options = AssetOptions(
        name="netpath_psimi_interactions",
        version="unversioned",
        profile=AssetProfile(
            subject="the interactions a pathway database states in its PSI-MI export",
            coverage=(
                "every interaction element of every entry, with its vocabulary type, "
                "its reference and the participants it lists by position"
            ),
            authority=AssetAuthority.PRIMARY,
            basis=(
                "the database's PSI-MI level 2.5 XML, one interaction element per "
                "curated interaction with its participant list and type"
            ),
        ),
        layout=AssetLayout(
            kind="xml",
            locator=str(SOURCES),
            format="xml_attributes",
            properties={
                "element": "interaction",
                "attributes": "id",
                "children": (
                    "type_label=interactionType/names/shortLabel,"
                    "type_id=interactionType/xref/primaryRef@id,"
                    "pmid=interactionType/xref/secondaryRef@id,"
                    "participant_1=participantList/participant[1]/interactorRef,"
                    "participant_2=participantList/participant[2]/interactorRef,"
                    "participant_3=participantList/participant[3]/interactorRef"
                ),
                # The entry an interaction sits in; its identifiers are local to it
                # and the participants reference interactors the same entry names.
                "context": "entry",
                "member": "PSI-MI/*.xml",
            },
            members={"netpath_interaction_rows": "url__NetPath_PSI-MI.zip"},
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Read the interactions the export states in each pathway entry, with "
                "the vocabulary type it gives, the reference and the participants it "
                "lists by position, so a consumer can follow what a pathway's proteins "
                "were shown to bind.",
                limitations=(
                    Limitation(
                        "The export states a run of participants in the order they "
                        "appear; the graph reads the first three by position, which is "
                        "all a binary interaction needs and enough to tell a larger "
                        "one apart."
                    ),
                    Limitation(
                        "The participants reference interactors by an identifier local "
                        "to the entry, which the interactor rows also state, so the two "
                        "are joined within an entry."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "One row is one interaction element of one pathway entry, with the "
                    "type, the reference and the participant references it states."
                ),
            ),
        ),
    )
