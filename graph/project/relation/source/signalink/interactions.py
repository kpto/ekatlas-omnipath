"""The signalling interaction rows, as the resource states them."""

from ekatlas import (
    Contract, Definition, Field, FieldDefinition, Limitation, Meaning, Omitted,
    Purpose, SourceRelation, SourceRelationOptions, field,
)

from project.asset.signalink import Signalink


def _text(value: str, absence: str) -> FieldDefinition:
    return FieldDefinition(value, null_meaning=absence)


class SignalinkInteractions(SourceRelation[Signalink]):
    options = SourceRelationOptions(
        name="signalink_interactions",
        contract=Contract(
            definition=Definition(
                grain="one row per protein pair and its evidence",
                identity=("interactor_a_node_name", "interactor_b_node_name", "interaction_identifiers"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the protein pairs the resource states, one row per pair and "
                    "the evidence it records.",
                    limitations=(Limitation("A row is the resource's own curation."),),
                ),
            ),
        ),
    )

    interactor_a_node_name: Field[str] = field(
        definition=_text("The first protein's identifier with its system.", "The row states none."),
        meaning=Omitted,
    )
    interactor_b_node_name: Field[str] = field(
        definition=_text("The second protein's identifier with its system.", "The row states none."),
        meaning=Omitted,
    )
    source_db: Field[str] = field(
        definition=_text("The database the row derives from.", "The row states none."),
        meaning=Omitted,
    )
    interaction_identifiers: Field[str] = field(
        definition=_text("The identifiers the row carries.", "The row states none."),
        meaning=Omitted,
    )
    layer: Field[str] = field(
        definition=_text("The layer the resource assigns.", "The row states none."),
        meaning=Omitted,
    )
