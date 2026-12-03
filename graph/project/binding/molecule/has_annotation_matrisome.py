"""Bind the matrisome rows to the HAS_ANNOTATION edge."""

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
from project.relation.source.matrisome.genes import MatrisomeRows


rows = MatrisomeRows.row_source()


matrisome_has_annotation_binding = edge_binding(
    target=HasAnnotationEdge,
    rows=rows,
    bind=lambda row: EdgeValues(
        build_key=value_expression("HGNC:")
        .append(row.gene_symbol.alter_rows().drop_null())
        .append("::HAS_ANNOTATION::MATRISOME:")
        .append(row.gene_symbol.alter_rows().drop_null()),
        source_build_key=value_expression("HGNC:").append(
            row.gene_symbol.alter_rows().drop_null()
        ),
        target_build_key=value_expression("MATRISOME:").append(
            row.gene_symbol.alter_rows().drop_null()
        ),
        properties=HasAnnotationEdge(
            score=value_expression(None, logical_type=NullableType(FLOAT))
        ),
    ),
    name="matrisome_has_annotation",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The matrisome_rows relation fulfils the HAS_ANNOTATION use as the link "
                "from a gene to its matrix assignment: each row supplies one edge, "
                "keyed by the symbol and the annotation.",
                limitations=(Limitation("The edge carries no score."),),
            ),
            claims=(Claim("One matrisome row produces one HAS_ANNOTATION edge."),),
        ),
    ),
)
