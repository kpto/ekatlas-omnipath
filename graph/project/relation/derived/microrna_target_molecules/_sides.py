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
from project.relation.derived.mir2dis_actions.relation import Mir2DisActions
from project.relation.derived.ncrdeath_actions.relation import NcRDeathActions
from project.relation.derived.mirecords_targets.relation import MirecordsTargets


targets = MicroRnaTargets.row_source()
other_rnas = NcRDeathActions.row_source()
disease_pairs = Mir2DisActions.row_source()
validated = MirecordsTargets.row_source()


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


class NcRDeathRnaSideRows(Stage(other_rnas)):
    options = StageOptions(
        name="ncrdeath_rna_side_rows",
        definition=Definition(
            grain="one row per action, naming the non-coding RNA",
            identity=("pair_key",),
        ),
    )

    pair_key = computed_field(
        other_rnas.shape.mirna_symbol.alter_rows().drop_null()
        .append("::")
        .append(other_rnas.shape.gene_symbol.alter_rows().drop_null())
        .append("::")
        .append(other_rnas.shape.pmid.alter_rows().drop_null()),
        meaning=Omitted,
    )
    symbol = computed_field(
        value_expression("MIRNA:").append(
            other_rnas.shape.mirna_symbol.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )
    namespace = computed_field(value_expression("MIRNA"), meaning=Omitted)


class NcRDeathGeneSideRows(Stage(other_rnas)):
    options = StageOptions(
        name="ncrdeath_gene_side_rows",
        definition=Definition(
            grain="one row per action, naming the target gene",
            identity=("pair_key",),
        ),
    )

    pair_key = computed_field(
        other_rnas.shape.mirna_symbol.alter_rows().drop_null()
        .append("::")
        .append(other_rnas.shape.gene_symbol.alter_rows().drop_null())
        .append("::")
        .append(other_rnas.shape.pmid.alter_rows().drop_null()),
        meaning=Omitted,
    )
    symbol = computed_field(
        value_expression("HGNC:").append(
            other_rnas.shape.gene_symbol.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )
    namespace = computed_field(value_expression("HGNC"), meaning=Omitted)


class Mir2DisRnaSideRows(Stage(disease_pairs)):
    options = StageOptions(
        name="mir2dis_rna_side_rows",
        definition=Definition(
            grain="one row per pair, naming the microRNA",
            identity=("pair_key",),
        ),
    )

    pair_key = computed_field(
        disease_pairs.shape.mirna_symbol.alter_rows().drop_null()
        .append("::")
        .append(disease_pairs.shape.gene_symbol.alter_rows().drop_null()),
        meaning=Omitted,
    )
    symbol = computed_field(
        value_expression("MIRNA:").append(
            disease_pairs.shape.mirna_symbol.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )
    namespace = computed_field(value_expression("MIRNA"), meaning=Omitted)


class Mir2DisGeneSideRows(Stage(disease_pairs)):
    options = StageOptions(
        name="mir2dis_gene_side_rows",
        definition=Definition(
            grain="one row per pair, naming the target gene",
            identity=("pair_key",),
        ),
    )

    pair_key = computed_field(
        disease_pairs.shape.mirna_symbol.alter_rows().drop_null()
        .append("::")
        .append(disease_pairs.shape.gene_symbol.alter_rows().drop_null()),
        meaning=Omitted,
    )
    symbol = computed_field(
        value_expression("HGNC:").append(
            disease_pairs.shape.gene_symbol.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )
    namespace = computed_field(value_expression("HGNC"), meaning=Omitted)


class MirecordsRnaSideRows(Stage(validated)):
    options = StageOptions(
        name="mirecords_rna_side_rows",
        definition=Definition(
            grain="one row per validated pair, naming the microRNA",
            identity=("pair_key",),
        ),
    )

    pair_key = computed_field(
        validated.shape.mirna_symbol.alter_rows().drop_null()
        .append("::")
        .append(validated.shape.gene_symbol.alter_rows().drop_null())
        .append("::")
        .append(validated.shape.pmid.alter_rows().drop_null()),
        meaning=Omitted,
    )
    symbol = computed_field(
        value_expression("MIRNA:").append(
            validated.shape.mirna_symbol.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )
    namespace = computed_field(value_expression("MIRNA"), meaning=Omitted)


class MirecordsGeneSideRows(Stage(validated)):
    options = StageOptions(
        name="mirecords_gene_side_rows",
        definition=Definition(
            grain="one row per validated pair, naming the target gene",
            identity=("pair_key",),
        ),
    )

    pair_key = computed_field(
        validated.shape.mirna_symbol.alter_rows().drop_null()
        .append("::")
        .append(validated.shape.gene_symbol.alter_rows().drop_null())
        .append("::")
        .append(validated.shape.pmid.alter_rows().drop_null()),
        meaning=Omitted,
    )
    symbol = computed_field(
        value_expression("HGNC:").append(
            validated.shape.gene_symbol.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )
    namespace = computed_field(value_expression("HGNC"), meaning=Omitted)
