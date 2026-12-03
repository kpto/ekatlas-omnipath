"""Project each drug interaction row onto the two drugs it names."""

from ekatlas import (
    Definition,
    Omitted,
    Stage,
    StageOptions,
    computed_field,
    value_expression,
)

from project.relation.source.twosides.interactions import TwosidesInteractions


rows = TwosidesInteractions.row_source()


class TwosidesFirstDrugRows(Stage(rows)):
    options = StageOptions(
        name="twosides_first_drug_rows",
        definition=Definition(
            grain="one row per reported pair, naming the first drug",
            identity=("drug_key",),
        ),
    )

    drug_key = computed_field(
        rows.shape.drug_1_rxnorm_id.alter_rows().drop_null(), meaning=Omitted
    )
    symbol = computed_field(
        value_expression("RXNORM:").append(
            rows.shape.drug_1_rxnorm_id.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )
    namespace = computed_field(value_expression("RXNORM"), meaning=Omitted)


class TwosidesSecondDrugRows(Stage(rows)):
    options = StageOptions(
        name="twosides_second_drug_rows",
        definition=Definition(
            grain="one row per reported pair, naming the second drug",
            identity=("drug_key",),
        ),
    )

    drug_key = computed_field(
        rows.shape.drug_2_rxnorm_id.alter_rows().drop_null(), meaning=Omitted
    )
    symbol = computed_field(
        value_expression("RXNORM:").append(
            rows.shape.drug_2_rxnorm_id.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )
    namespace = computed_field(value_expression("RXNORM"), meaning=Omitted)
