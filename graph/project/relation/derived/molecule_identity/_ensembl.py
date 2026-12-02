"""The gene identifiers a genome system states, read as identity links."""

from ekatlas import (
    Definition,
    Omitted,
    Stage,
    StageOptions,
    computed_field,
    value_expression,
)



from project.relation.source.ensembl.genes import EnsemblGeneRows

genes = EnsemblGeneRows.row_source()

# A row states a genome-system identifier and a symbol: two systems on one row,
# which is the condition for an identity link. Rows that state no symbol name
# nothing to link to.
rows = genes.where(lambda row: row.gene_symbol.alter_rows().drop_null().equals("").not_())


class EnsemblGeneToSymbolRows(Stage(rows)):
    options = StageOptions(
        name="ensembl_gene_to_symbol_rows",
        definition=Definition(
            grain="one row per genome-system identifier and the symbol it is stated with",
            identity=("link_key",),
        ),
    )

    link_key = computed_field(
        rows.shape.ensembl_gene.alter_rows().drop_null()
        .append("::")
        .append(rows.shape.gene_symbol.alter_rows().drop_null()),
        meaning=Omitted,
    )
    source_symbol = computed_field(
        value_expression("ENSEMBL:").append(
            rows.shape.ensembl_gene.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )
    canonical_symbol = computed_field(
        value_expression("HGNC:").append(
            rows.shape.gene_symbol.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )
