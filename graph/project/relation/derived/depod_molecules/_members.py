"""Project each phosphatase-substrate row onto its two participants."""

from ekatlas import Definition, Omitted, Stage, StageOptions, computed_field, value_expression

from project.relation.source.depod.modifications import PhosphataseSubstrates


rows = PhosphataseSubstrates.row_source()


class EnzymeRows(Stage(rows)):
    options = StageOptions(
        name="depod_enzyme_rows",
        definition=Definition(grain="one row per pair, naming the enzyme", identity=("molecule_key",)),
    )

    molecule_key = computed_field(rows.shape.phosphatase.alter_rows().drop_null(), meaning=Omitted)
    symbol = computed_field(
        value_expression("DEPOD:").append(rows.shape.phosphatase.alter_rows().drop_null()),
        meaning=Omitted,
    )
    namespace = computed_field(value_expression("DEPOD"), meaning=Omitted)


class SubstrateRows(Stage(rows)):
    options = StageOptions(
        name="depod_substrate_rows",
        definition=Definition(grain="one row per pair, naming the substrate", identity=("molecule_key",)),
    )

    molecule_key = computed_field(rows.shape.substrate.alter_rows().drop_null(), meaning=Omitted)
    symbol = computed_field(
        value_expression("DEPOD:").append(rows.shape.substrate.alter_rows().drop_null()),
        meaning=Omitted,
    )
    namespace = computed_field(value_expression("DEPOD"), meaning=Omitted)
