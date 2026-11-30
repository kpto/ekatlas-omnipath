"""Project each enzyme-substrate row onto its two molecules."""

from ekatlas import Definition, Omitted, Stage, StageOptions, computed_field, value_expression

from project.relation.source.dbptm.substrates import DbptmSubstrates


rows = DbptmSubstrates.row_source()


class EnzymeRows(Stage(rows)):
    options = StageOptions(
        name="dbptm_enzyme_rows",
        definition=Definition(grain="one row per modification, naming the enzyme", identity=("molecule_key",)),
    )

    molecule_key = computed_field(rows.shape.kinase.alter_rows().drop_null(), meaning=Omitted)
    symbol = computed_field(
        value_expression("HGNC:").append(rows.shape.kinase.alter_rows().drop_null()), meaning=Omitted
    )
    namespace = computed_field(value_expression("HGNC"), meaning=Omitted)


class SubstrateRows(Stage(rows)):
    options = StageOptions(
        name="dbptm_substrate_rows",
        definition=Definition(grain="one row per modification, naming the substrate", identity=("molecule_key",)),
    )

    molecule_key = computed_field(rows.shape.substrate.alter_rows().drop_null(), meaning=Omitted)
    symbol = computed_field(
        value_expression("UNIPROT:").append(rows.shape.substrate.alter_rows().drop_null()),
        meaning=Omitted,
    )
    namespace = computed_field(value_expression("UNIPROT"), meaning=Omitted)
