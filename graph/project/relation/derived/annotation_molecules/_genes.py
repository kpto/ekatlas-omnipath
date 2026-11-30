"""Project each association row onto the molecule it is about."""

from ekatlas import (
    Definition,
    Omitted,
    Stage,
    StageOptions,
    computed_field,
    value_expression,
)

from project.relation.source.disgenet.gene_disease import DisgenetAssociations


associations = DisgenetAssociations.row_source()


class AnnotatedGeneRows(Stage(associations)):
    options = StageOptions(
        name="annotated_gene_rows",
        definition=Definition(
            grain="one row per gene, disease and asserting curation",
            identity=("geneid", "diseaseid", "source"),
        ),
    )

    geneid = computed_field(associations.shape.geneid, meaning=Omitted)
    diseaseid = computed_field(associations.shape.diseaseid, meaning=Omitted)
    source = computed_field(associations.shape.source, meaning=Omitted)
    symbol = computed_field(
        value_expression("ENTREZ:").append(
            associations.shape.geneid.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )
    namespace = computed_field(value_expression("ENTREZ"), meaning=Omitted)
