"""Extract the vocabulary identifier a curated cell states beside its label."""

from ekatlas import (
    Definition,
    Omitted,
    Stage,
    StageOptions,
    computed_field,
)

from project.relation.source.innatedb.ppi import InnateDbInteractions


interactions = InnateDbInteractions.row_source()


class ExchangeTermRows(Stage(interactions)):
    options = StageOptions(
        name="exchange_term_rows",
        definition=Definition(
            grain="one row per interaction record, with the vocabulary identifier it states",
            identity=(
                "unique_identifier_a",
                "unique_identifier_b",
                "interaction_detection_method",
                "pmid",
            ),
        ),
    )

    unique_identifier_a = computed_field(
        interactions.shape.unique_identifier_a, meaning=Omitted
    )
    unique_identifier_b = computed_field(
        interactions.shape.unique_identifier_b, meaning=Omitted
    )
    interaction_detection_method = computed_field(
        interactions.shape.interaction_detection_method, meaning=Omitted
    )
    interaction_type = computed_field(
        interactions.shape.interaction_type, meaning=Omitted
    )
    pmid = computed_field(interactions.shape.pmid, meaning=Omitted)
    source_database = computed_field(
        interactions.shape.source_database, meaning=Omitted
    )

    # Each cell states a term and its label, as psi-mi:"MI:0007"(anti tag ...).
    # The identifier is the text after the first colon and before the label.
    detection_method_id = computed_field(
        interactions.shape.interaction_detection_method.alter_rows()
        .drop_null()
        .after_separator(":")
        .before_separator("(")
        .replace('"', ""),
        meaning=Omitted,
    )
    interaction_type_id = computed_field(
        interactions.shape.interaction_type.alter_rows()
        .drop_null()
        .after_separator(":")
        .before_separator("(")
        .replace('"', ""),
        meaning=Omitted,
    )
