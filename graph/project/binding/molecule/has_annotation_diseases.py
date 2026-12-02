"""Bind the gene-disease rows to the HAS_ANNOTATION edge."""

from ekatlas import (
    FLOAT,
    BindingOptions,
    Claim,
    EdgeValues,
    Limitation,
    Meaning,
    NullableType,
    Purpose,
    edge_binding,
    value_expression,
)

from project.graph.molecule.has_annotation__annotation import HasAnnotationEdge
from project.relation.source.diseases.associations import DiseasesRows


rows = DiseasesRows.row_source()


diseases_has_annotation_binding = edge_binding(
    target=HasAnnotationEdge,
    rows=rows,
    bind=lambda row: EdgeValues(
        build_key=value_expression("HGNC:")
        .append(row.gene_symbol.alter_rows().drop_null())
        .append("::HAS_ANNOTATION::JENSENLAB:")
        .append(row.gene_symbol.alter_rows().drop_null())
        .append("::")
        .append(row.disease_id.alter_rows().drop_null()),
        source_build_key=value_expression("HGNC:").append(
            row.gene_symbol.alter_rows().drop_null()
        ),
        target_build_key=value_expression("JENSENLAB:")
        .append(row.gene_symbol.alter_rows().drop_null())
        .append("::")
        .append(row.disease_id.alter_rows().drop_null()),
        properties=HasAnnotationEdge(
            score=value_expression(None, logical_type=NullableType(FLOAT))
        ),
    ),
    name="diseases_has_annotation",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The diseases_rows relation fulfils the HAS_ANNOTATION use as the link "
                "from a gene to the disease the resource associates it with: each row "
                "supplies one edge, keyed by the gene and the annotation.",
                limitations=(Limitation("The edge carries no score."),),
            ),
            claims=(Claim("One association row produces one HAS_ANNOTATION edge."),),
        ),
    ),
)
