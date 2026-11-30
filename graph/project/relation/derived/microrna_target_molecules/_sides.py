"""Project each microRNA-target row onto the molecule on one side."""

from ekatlas import (
    Definition,
    Omitted,
    Stage,
    StageOptions,
    computed_field,
    value_expression,
)

from project.relation.derived.microrna_targets.relation import MicroRnaTargets


targets = MicroRnaTargets.row_source()


class MicroRnaSideRows(Stage(targets)):
    options = StageOptions(
        name="microrna_side_rows",
        definition=Definition(
            grain="one row per pair, naming the microRNA",
            identity=("pair_key",),
        ),
    )

    pair_key = computed_field(
        targets.shape.mirna_symbol.alter_rows()
        .drop_null()
        .append("::")
        .append(targets.shape.gene_symbol.alter_rows().drop_null())
        .append("::")
        .append(targets.shape.pmid.alter_rows().drop_null()),
        meaning=Omitted,
    )
    symbol = computed_field(
        value_expression("MIRNA:").append(
            targets.shape.mirna_symbol.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )
    namespace = computed_field(value_expression("MIRNA"), meaning=Omitted)


class TargetGeneSideRows(Stage(targets)):
    options = StageOptions(
        name="target_gene_side_rows",
        definition=Definition(
            grain="one row per pair, naming the target gene",
            identity=("pair_key",),
        ),
    )

    pair_key = computed_field(
        targets.shape.mirna_symbol.alter_rows()
        .drop_null()
        .append("::")
        .append(targets.shape.gene_symbol.alter_rows().drop_null())
        .append("::")
        .append(targets.shape.pmid.alter_rows().drop_null()),
        meaning=Omitted,
    )
    symbol = computed_field(
        value_expression("HGNC:").append(
            targets.shape.gene_symbol.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )
    namespace = computed_field(value_expression("HGNC"), meaning=Omitted)
