"""Project each expression row onto the gene it is about."""

from ekatlas import Definition, Omitted, Stage, StageOptions, computed_field, value_expression

from project.relation.source.proteinatlas.expression import ProteinAtlasExpression


rows = ProteinAtlasExpression.row_source()


class ExpressionMemberRows(Stage(rows)):
    options = StageOptions(
        name="expression_member_rows",
        definition=Definition(
            grain="one row per gene, tissue and cell type, naming the gene",
            identity=("gene", "tissue", "cell_type"),
        ),
    )

    gene = computed_field(rows.shape.gene, meaning=Omitted)
    tissue = computed_field(rows.shape.tissue, meaning=Omitted)
    cell_type = computed_field(rows.shape.cell_type, meaning=Omitted)
    symbol = computed_field(
        value_expression("HGNC:").append(rows.shape.gene.alter_rows().drop_null()),
        meaning=Omitted,
    )
    namespace = computed_field(value_expression("HGNC"), meaning=Omitted)

