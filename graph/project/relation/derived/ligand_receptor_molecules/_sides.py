"""Project each ligand-receptor row onto the molecule on one side."""

from ekatlas import (
    Definition,
    Omitted,
    Stage,
    StageOptions,
    computed_field,
    value_expression,
)

from project.relation.source.connectomedb2020.ligand_receptor import (
    ConnectomeDbPairs,
)
from project.relation.source.embrace.pairs import EmbracePairs


pairs = ConnectomeDbPairs.row_source()
workbook = EmbracePairs.row_source()


class LigandSideRows(Stage(pairs)):
    options = StageOptions(
        name="ligand_side_rows",
        definition=Definition(
            grain="one row per pair, naming the ligand",
            identity=("pair_key",),
        ),
    )

    pair_key = computed_field(
        pairs.shape.ligand_gene_symbol.alter_rows()
        .drop_null()
        .append("::")
        .append(pairs.shape.receptor_gene_symbol.alter_rows().drop_null()),
        meaning=Omitted,
    )
    symbol = computed_field(
        value_expression("HGNC:").append(
            pairs.shape.ligand_gene_symbol.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )
    namespace = computed_field(value_expression("HGNC"), meaning=Omitted)


class ReceptorSideRows(Stage(pairs)):
    options = StageOptions(
        name="receptor_side_rows",
        definition=Definition(
            grain="one row per pair, naming the receptor",
            identity=("pair_key",),
        ),
    )

    pair_key = computed_field(
        pairs.shape.ligand_gene_symbol.alter_rows()
        .drop_null()
        .append("::")
        .append(pairs.shape.receptor_gene_symbol.alter_rows().drop_null()),
        meaning=Omitted,
    )
    symbol = computed_field(
        value_expression("HGNC:").append(
            pairs.shape.receptor_gene_symbol.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )
    namespace = computed_field(value_expression("HGNC"), meaning=Omitted)


class WorkbookLigandRows(Stage(workbook)):
    options = StageOptions(
        name="workbook_ligand_rows",
        definition=Definition(
            grain="one row per pair, naming the ligand",
            identity=("pair_key",),
        ),
    )

    pair_key = computed_field(
        workbook.shape.ligand_symbol.alter_rows()
        .drop_null()
        .append("::")
        .append(workbook.shape.receptor_symbol.alter_rows().drop_null()),
        meaning=Omitted,
    )
    symbol = computed_field(
        value_expression("HGNC:").append(
            workbook.shape.ligand_symbol.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )
    namespace = computed_field(value_expression("HGNC"), meaning=Omitted)


class WorkbookReceptorRows(Stage(workbook)):
    options = StageOptions(
        name="workbook_receptor_rows",
        definition=Definition(
            grain="one row per pair, naming the receptor",
            identity=("pair_key",),
        ),
    )

    pair_key = computed_field(
        workbook.shape.ligand_symbol.alter_rows()
        .drop_null()
        .append("::")
        .append(workbook.shape.receptor_symbol.alter_rows().drop_null()),
        meaning=Omitted,
    )
    symbol = computed_field(
        value_expression("HGNC:").append(
            workbook.shape.receptor_symbol.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )
    namespace = computed_field(value_expression("HGNC"), meaning=Omitted)
