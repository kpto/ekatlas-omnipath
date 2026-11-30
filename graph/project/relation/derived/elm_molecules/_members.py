"""Project each motif instance onto the protein it belongs to."""

from ekatlas import Definition, Omitted, Stage, StageOptions, computed_field, value_expression

from project.relation.source.elm_inst.instances import ElmInstances


rows = ElmInstances.row_source()


class ProteinRows(Stage(rows)):
    options = StageOptions(
        name="elm_protein_rows",
        definition=Definition(grain="one row per instance, naming the protein", identity=("protein_key",)),
    )

    protein_key = computed_field(rows.shape.primary_acc.alter_rows().drop_null(), meaning=Omitted)
    symbol = computed_field(
        value_expression("UNIPROT:").append(rows.shape.primary_acc.alter_rows().drop_null()),
        meaning=Omitted,
    )
    namespace = computed_field(value_expression("UNIPROT"), meaning=Omitted)
