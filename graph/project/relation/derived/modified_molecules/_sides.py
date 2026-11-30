"""Project each modification row onto the molecule on one side."""

from ekatlas import (
    Definition,
    Omitted,
    Stage,
    StageOptions,
    computed_field,
    value_expression,
)

from project.relation.source.psite_kin.kinase_substrates import (
    PsiteKinaseSubstratesRows,
)


modifications = PsiteKinaseSubstratesRows.row_source()


class EnzymeSideRows(Stage(modifications)):
    options = StageOptions(
        name="enzyme_side_rows",
        definition=Definition(
            grain="one row per modification, naming the enzyme",
            identity=("modification_key",),
        ),
    )

    modification_key = computed_field(
        modifications.shape.kin_acc_id.alter_rows()
        .drop_null()
        .append("::")
        .append(modifications.shape.sub_acc_id.alter_rows().drop_null())
        .append("::")
        .append(modifications.shape.sub_mod_rsd.alter_rows().drop_null()),
        meaning=Omitted,
    )
    symbol = computed_field(
        value_expression("UNIPROT:").append(
            modifications.shape.kin_acc_id.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )
    namespace = computed_field(value_expression("UNIPROT"), meaning=Omitted)


class SubstrateSideRows(Stage(modifications)):
    options = StageOptions(
        name="substrate_side_rows",
        definition=Definition(
            grain="one row per modification, naming the substrate",
            identity=("modification_key",),
        ),
    )

    modification_key = computed_field(
        modifications.shape.kin_acc_id.alter_rows()
        .drop_null()
        .append("::")
        .append(modifications.shape.sub_acc_id.alter_rows().drop_null())
        .append("::")
        .append(modifications.shape.sub_mod_rsd.alter_rows().drop_null()),
        meaning=Omitted,
    )
    symbol = computed_field(
        value_expression("UNIPROT:").append(
            modifications.shape.sub_acc_id.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )
    namespace = computed_field(value_expression("UNIPROT"), meaning=Omitted)
