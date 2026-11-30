"""Project each phenotype annotation onto the gene it is about."""

from ekatlas import Definition, Omitted, Stage, StageOptions, computed_field, value_expression

from project.relation.source.hpo_genes.annotations import HpoAnnotations


rows = HpoAnnotations.row_source()


class HpoGeneRows(Stage(rows)):
    options = StageOptions(
        name="hpo_gene_rows",
        definition=Definition(
            grain="one row per annotation, naming the gene",
            identity=("gene_key",),
        ),
    )

    gene_key = computed_field(rows.shape.ncbi_gene_id.alter_rows().drop_null(), meaning=Omitted)
    symbol = computed_field(
        value_expression("ENTREZ:").append(rows.shape.ncbi_gene_id.alter_rows().drop_null()),
        meaning=Omitted,
    )
    namespace = computed_field(value_expression("ENTREZ"), meaning=Omitted)
