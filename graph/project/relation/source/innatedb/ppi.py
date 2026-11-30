"""The physical interaction rows, as the exchange format states them."""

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

from project.asset.innatedb import InnateDb


def _text(value: str, absence: str) -> FieldDefinition:
    return FieldDefinition(value, null_meaning=absence)


class InnateDbInteractions(SourceRelation[InnateDb]):
    options = SourceRelationOptions(
        name="physical",
        contract=Contract(
            definition=Definition(
                grain="one row per interaction pair, detection method and reference",
                identity=(
                    "unique_identifier_a",
                    "unique_identifier_b",
                    "interaction_detection_method",
                    "pmid",
                ),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the physical interactions the resource states, one row per "
                    "pair, detection method and reference.",
                    limitations=(
                        Limitation(
                            "A row is one curation of one publication; the same pair "
                            "appears once per experiment that supports it."
                        ),
                    ),
                ),
            ),
        ),
    )

    unique_identifier_a: Field[str] = field(
        definition=_text(
            "The first participant's curator identifier in the resource's own system.",
            "The source states no identifier for the first participant.",
        ),
        meaning=Omitted,
    )
    unique_identifier_b: Field[str] = field(
        definition=_text(
            "The second participant's curator identifier in the resource's own system.",
            "The source states no identifier for the second participant.",
        ),
        meaning=Omitted,
    )
    alias_a: Field[str] = field(
        definition=_text(
            "The first participant's aliases as the format joins them into one list.",
            "The source states no alias for the first participant.",
        ),
        meaning=Omitted,
    )
    alias_b: Field[str] = field(
        definition=_text(
            "The second participant's aliases as the format joins them into one list.",
            "The source states no alias for the second participant.",
        ),
        meaning=Omitted,
    )
    interaction_detection_method: Field[str] = field(
        definition=_text(
            "The detection method the resource records, in the exchange format's "
            "ontology terms.",
            "The resource records no method.",
        ),
        meaning=Omitted,
    )
    interaction_type: Field[str] = field(
        definition=_text(
            "The interaction type the resource records, in the exchange format's "
            "ontology terms.",
            "The resource records no type.",
        ),
        meaning=Omitted,
    )
    pmid: Field[str] = field(
        definition=_text(
            "The publication identifier the resource records.",
            "The resource gives no reference.",
        ),
        meaning=Omitted,
    )
    source_database: Field[str] = field(
        definition=_text(
            "The database the resource attributes the row to.",
            "The resource names none.",
        ),
        meaning=Omitted,
    )
    ncbi_taxid_a: Field[str] = field(
        definition=_text(
            "The organism the resource states for the first participant.",
            "The resource states no organism.",
        ),
        meaning=Omitted,
    )
    ncbi_taxid_b: Field[str] = field(
        definition=_text(
            "The organism the resource states for the second participant.",
            "The resource states no organism.",
        ),
        meaning=Omitted,
    )
