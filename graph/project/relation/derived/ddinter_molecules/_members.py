"""Project each drug interaction row onto the two drugs it names."""

from ekatlas import Definition, Omitted, Stage, StageOptions, computed_field, value_expression

from project.relation.source.ddinter.interactions import DdinterInteractions


rows = DdinterInteractions.row_source()


class FirstDrugRows(Stage(rows)):
    options = StageOptions(
        name="ddinter_first_drug_rows",
        definition=Definition(
            grain="one row per interaction, naming the first drug",
            identity=("drug_key",),
        ),
    )

    drug_key = computed_field(rows.shape.ddinterid_a.alter_rows().drop_null(), meaning=Omitted)
    symbol = computed_field(
        value_expression("DDINTER:").append(rows.shape.ddinterid_a.alter_rows().drop_null()),
        meaning=Omitted,
    )
    namespace = computed_field(value_expression("DDINTER"), meaning=Omitted)


class SecondDrugRows(Stage(rows)):
    options = StageOptions(
        name="ddinter_second_drug_rows",
        definition=Definition(
            grain="one row per interaction, naming the second drug",
            identity=("drug_key",),
        ),
    )

    drug_key = computed_field(rows.shape.ddinterid_b.alter_rows().drop_null(), meaning=Omitted)
    symbol = computed_field(
        value_expression("DDINTER:").append(rows.shape.ddinterid_b.alter_rows().drop_null()),
        meaning=Omitted,
    )
    namespace = computed_field(value_expression("DDINTER"), meaning=Omitted)
