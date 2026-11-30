"""Project each interaction row onto the molecule on one side."""

from ekatlas import (
    Definition,
    Omitted,
    Stage,
    StageOptions,
    computed_field,
    value_expression,
)

from project.relation.source.dgidb.interactions import DgidbInteractions


interactions = DgidbInteractions.row_source()


class GeneSideRows(Stage(interactions)):
    options = StageOptions(
        name="gene_side_rows",
        definition=Definition(
            grain="one row per interaction report, naming the gene",
            identity=("interaction_key",),
        ),
    )

    interaction_key = computed_field(
        interactions.shape.gene_name.alter_rows()
        .drop_null()
        .append("::")
        .append(interactions.shape.drug_concept_id.alter_rows().drop_null())
        .append("::")
        .append(
            interactions.shape.interaction_source_db_name.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )
    symbol = computed_field(
        value_expression("HGNC:").append(
            interactions.shape.gene_name.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )
    namespace = computed_field(value_expression("HGNC"), meaning=Omitted)


class DrugSideRows(Stage(interactions)):
    options = StageOptions(
        name="drug_side_rows",
        definition=Definition(
            grain="one row per interaction report, naming the drug",
            identity=("interaction_key",),
        ),
    )

    interaction_key = computed_field(
        interactions.shape.gene_name.alter_rows()
        .drop_null()
        .append("::")
        .append(interactions.shape.drug_concept_id.alter_rows().drop_null())
        .append("::")
        .append(
            interactions.shape.interaction_source_db_name.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )
    symbol = computed_field(
        interactions.shape.drug_concept_id.alter_rows().drop_null(), meaning=Omitted
    )
    namespace = computed_field(
        interactions.shape.drug_concept_id.alter_rows()
        .drop_null()
        .before_separator(":"),
        meaning=Omitted,
    )
