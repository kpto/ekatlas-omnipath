"""Project each gene and condition pair onto the gene it is about."""

from ekatlas import Definition, Omitted, Stage, StageOptions, computed_field, value_expression

from project.relation.derived.clinvar_gene_conditions.relation import (
    ClinVarGeneConditions,
)


rows = ClinVarGeneConditions.row_source()


class ClinVarGeneRows(Stage(rows)):
    options = StageOptions(
        name="clinvar_gene_rows",
        definition=Definition(
            grain="one row per pair, naming the gene",
            identity=("gene_key",),
        ),
    )

    gene_key = computed_field(rows.shape.gene_symbol, meaning=Omitted)
    symbol = computed_field(
        value_expression("HGNC:").append(rows.shape.gene_symbol),
        meaning=Omitted,
    )
    namespace = computed_field(value_expression("HGNC"), meaning=Omitted)
