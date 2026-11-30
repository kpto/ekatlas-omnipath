"""Project each reported pair onto the drug it is about."""

from ekatlas import Definition, Omitted, Stage, StageOptions, computed_field, value_expression

from project.relation.source.offsides.side_effects import OffsidesEffects


rows = OffsidesEffects.row_source()


class OffsidesDrugRows(Stage(rows)):
    options = StageOptions(
        name="offsides_drug_rows",
        definition=Definition(
            grain="one row per reported pair, naming the drug",
            identity=("drug_key",),
        ),
    )

    drug_key = computed_field(rows.shape.drug_rxnorn_id.alter_rows().drop_null(), meaning=Omitted)
    symbol = computed_field(
        value_expression("RXNORM:").append(rows.shape.drug_rxnorn_id.alter_rows().drop_null()),
        meaning=Omitted,
    )
    namespace = computed_field(value_expression("RXNORM"), meaning=Omitted)
