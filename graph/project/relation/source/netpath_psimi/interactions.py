"""The interaction rows, as the export states them."""

from ekatlas import (
    Contract, Definition, Field, FieldDefinition, Limitation, Meaning, Omitted,
    Purpose, SourceRelation, SourceRelationOptions, field,
)

from project.asset.netpath_psimi_interactions import NetPathInteractions


def _text(value: str, absence: str) -> FieldDefinition:
    return FieldDefinition(value, null_meaning=absence)


class NetPathInteractionRows(SourceRelation[NetPathInteractions]):
    options = SourceRelationOptions(
        name="netpath_interaction_rows",
        contract=Contract(
            definition=Definition(
                grain="one row per interaction element of one pathway entry",
                identity=("source_file", "entry", "id"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the interactions the export names, one row per element, with "
                    "the type, the reference and the first three participants it lists.",
                    limitations=(
                        Limitation(
                            "The participant references are positional; a participant "
                            "beyond the third is not read."
                        ),
                    ),
                ),
            ),
        ),
    )

    source_file: Field[str] = field(
        definition=_text(
            "The pathway document the row was read from.",
            "The row names no document.",
        ),
        meaning=Omitted,
    )
    entry: Field[str] = field(
        definition=_text(
            "The one-based occurrence of the entry the row sits in.",
            "The row sits in no entry.",
        ),
        meaning=Omitted,
    )
    id: Field[str] = field(
        definition=_text(
            "The identifier the entry assigns the interaction.",
            "The row states no identifier.",
        ),
        meaning=Omitted,
    )
    type_label: Field[str] = field(
        definition=_text(
            "The name the export states for the interaction type.",
            "The row states no type.",
        ),
        meaning=Omitted,
    )
    type_id: Field[str] = field(
        definition=_text(
            "The vocabulary identifier of the interaction type.",
            "The row states no type identifier.",
        ),
        meaning=Omitted,
    )
    pmid: Field[str] = field(
        definition=_text(
            "The publication identifier the export records.",
            "The row gives no reference.",
        ),
        meaning=Omitted,
    )
    participant_1: Field[str] = field(
        definition=_text(
            "The first participant's interactor reference.",
            "The interaction lists no first participant.",
        ),
        meaning=Omitted,
    )
    participant_2: Field[str] = field(
        definition=_text(
            "The second participant's interactor reference.",
            "The interaction lists no second participant.",
        ),
        meaning=Omitted,
    )
    participant_3: Field[str] = field(
        definition=_text(
            "The third participant's interactor reference, read to tell a larger "
            "interaction apart from a binary one.",
            "The interaction lists no third participant.",
        ),
        meaning=Omitted,
    )
