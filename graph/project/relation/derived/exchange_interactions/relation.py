"""The exchange-format interactions, with their vocabulary identifiers."""

from ekatlas import (
    Claim,
    Contract,
    Definition,
    DerivedRelation,
    DerivedRelationOptions,
    FieldDefinition,
    Limitation,
    Meaning,
    Omitted,
    Purpose,
    computed_field,
)

from project.relation.derived.exchange_interactions._extract import (
    ExchangeTermRows,
)


term_rows = ExchangeTermRows.row_source()


class ExchangeInteractions(DerivedRelation(term_rows)):
    options = DerivedRelationOptions(
        name="exchange_interactions",
        contract=Contract(
            definition=Definition(
                grain="one row per interaction record, with the vocabulary identifiers it states",
                identity=(
                    "unique_identifier_a",
                    "unique_identifier_b",
                    "interaction_detection_method",
                    "pmid",
                ),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the exchange-format interactions with the vocabulary "
                    "identifier each cell states, so a consumer can follow a row to the "
                    "term that defines its method rather than parse a label.",
                    limitations=(
                        Limitation(
                            "The identifier is extracted from the cell's own format; a "
                            "cell that states a label without an identifier yields no "
                            "identifier and is left absent."
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "One row states the vocabulary identifier of the detection "
                        "method and of the interaction type its source recorded."
                    ),
                ),
            ),
        ),
    )

    unique_identifier_a = computed_field(
        term_rows.shape.unique_identifier_a,
        definition=FieldDefinition(
            "The first participant's curator identifier."
        ),
        meaning=Omitted,
    )
    unique_identifier_b = computed_field(
        term_rows.shape.unique_identifier_b,
        definition=FieldDefinition(
            "The second participant's curator identifier."
        ),
        meaning=Omitted,
    )
    interaction_detection_method = computed_field(
        term_rows.shape.interaction_detection_method,
        definition=FieldDefinition(
            "The detection method as the source writes it, with its label.",
            null_meaning="The record states no method.",
        ),
        meaning=Omitted,
    )
    interaction_type = computed_field(
        term_rows.shape.interaction_type,
        definition=FieldDefinition(
            "The interaction type as the source writes it, with its label."
        ),
        meaning=Omitted,
    )
    pmid = computed_field(
        term_rows.shape.pmid,
        definition=FieldDefinition("The publication identifier the source records."),
        meaning=Omitted,
    )
    source_database = computed_field(
        term_rows.shape.source_database,
        definition=FieldDefinition(
            "The database the resource attributes the row to.",
            null_meaning="The resource names none.",
        ),
        meaning=Omitted,
    )
    detection_method_id = computed_field(
        term_rows.shape.detection_method_id,
        definition=FieldDefinition(
            "The vocabulary identifier of the detection method.",
            null_meaning="The cell states no identifier.",
        ),
        meaning=Omitted,
    )
    interaction_type_id = computed_field(
        term_rows.shape.interaction_type_id,
        definition=FieldDefinition(
            "The vocabulary identifier of the interaction type.",
            null_meaning="The cell states no identifier.",
        ),
        meaning=Omitted,
    )
