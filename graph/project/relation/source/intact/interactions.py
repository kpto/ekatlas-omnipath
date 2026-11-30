"""The human interaction rows, as the exchange format states them."""

from ekatlas import (
    Contract,
    Definition,
    Field,
    FieldDefinition,
    Limitation,
    Meaning,
    Omitted,
    Purpose,
    SourceRelation,
    SourceRelationOptions,
    field,
)

from project.asset.intact import Intact


def _text(value: str, absence: str) -> FieldDefinition:
    return FieldDefinition(value, null_meaning=absence)


class IntactInteractions(SourceRelation[Intact]):
    options = SourceRelationOptions(
        name="intact_interactions",
        contract=Contract(
            definition=Definition(
                grain="one row per human interaction record, method and publication",
                identity=(
                    "interaction_identifier_s",
                    "interaction_detection_method_s",
                    "publication_identifier_s",
                ),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the human interaction records the resource states, one row per "
                    "pair, method and publication, with each participant's identifiers, "
                    "aliases and taxon.",
                    limitations=(
                        Limitation(
                            "A row is one curation of one publication; the same pair "
                            "appears once per method and publication that supports it."
                        ),
                    ),
                ),
            ),
        ),
    )

    id_s_interactor_a: Field[str] = field(
        definition=_text(
            "The first participant's identifier with the system it belongs to.",
            "The row states no identifier for the first participant.",
        ),
        meaning=Omitted,
    )
    id_s_interactor_b: Field[str] = field(
        definition=_text(
            "The second participant's identifier with the system it belongs to.",
            "The row states no identifier for the second participant.",
        ),
        meaning=Omitted,
    )
    alias_es_interactor_a: Field[str] = field(
        definition=_text(
            "The first participant's aliases, as the format joins them into one list.",
            "The row states no alias for the first participant.",
        ),
        meaning=Omitted,
    )
    alias_es_interactor_b: Field[str] = field(
        definition=_text(
            "The second participant's aliases, as the format joins them into one list.",
            "The row states no alias for the second participant.",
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
