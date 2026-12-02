"""The human interaction rows, as the exchange format states them."""

from ekatlas import (
    Contract, Definition, Field, FieldDefinition, Limitation, Meaning, Omitted,
    Purpose, SourceRelation, SourceRelationOptions, field,
)

from project.asset.domino import Domino


def _text(value: str, absence: str) -> FieldDefinition:
    return FieldDefinition(value, null_meaning=absence)


class DominoInteractions(SourceRelation[Domino]):
    options = SourceRelationOptions(
        name="domino_interactions",
        contract=Contract(
            definition=Definition(
                grain="one row per human interaction record",
                identity=("id_interactor_a", "id_interactor_b", "interaction_identifier_s"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the human interaction records the resource states, one row per "
                    "pair, with each participant's identifier and taxon.",
                    limitations=(
                        Limitation(
                            "A row is one curation; the same pair appears once per "
                            "record that supports it."
                        ),
                    ),
                ),
            ),
        ),
    )

    id_interactor_a: Field[str] = field(
        definition=_text(
            "The first participant's identifier with the system it belongs to.",
            "The row states no identifier for the first participant.",
        ),
        meaning=Omitted,
    )
    id_interactor_b: Field[str] = field(
        definition=_text(
            "The second participant's identifier with the system it belongs to.",
            "The row states no identifier for the second participant.",
        ),
        meaning=Omitted,
    )
    taxid_interactor_a: Field[str] = field(
        definition=_text(
            "The taxon the row states for the first participant.",
            "The row states no taxon for the first participant.",
        ),
        meaning=Omitted,
    )
    taxid_interactor_b: Field[str] = field(
        definition=_text(
            "The taxon the row states for the second participant.",
            "The row states no taxon for the second participant.",
        ),
        meaning=Omitted,
    )
    interaction_detection_method_s: Field[str] = field(
        definition=_text(
            "The detection method the row states.",
            "The row states no detection method.",
        ),
        meaning=Omitted,
    )
    publication_identifier_s: Field[str] = field(
        definition=_text(
            "The publications the row cites, as the format joins them.",
            "The row cites no publication.",
        ),
        meaning=Omitted,
    )
    interaction_identifier_s: Field[str] = field(
        definition=_text(
            "The resource's own identifier for the interaction.",
            "The row states no interaction identifier.",
        ),
        meaning=Omitted,
    )
