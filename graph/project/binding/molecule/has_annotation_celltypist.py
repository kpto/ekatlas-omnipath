"""Bind the atlas's cell-type markers to the HAS_ANNOTATION edge."""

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
from project.relation.derived.celltypist_annotations.relation import (
    CelltypistAnnotations,
)


rows = CelltypistAnnotations.row_source()


celltypist_has_annotation_binding = edge_binding(
    target=HasAnnotationEdge,
    rows=rows,
    bind=lambda row: EdgeValues(
        build_key=value_expression("HGNC:")
        .append(row.marker)
        .append("::HAS_ANNOTATION::CELLTYPIST:")
        .append(row.marker)
        .append("::")
        .append(row.cell_type),
        source_build_key=value_expression("HGNC:").append(row.marker),
        target_build_key=value_expression("CELLTYPIST:")
        .append(row.marker)
        .append("::")
        .append(row.cell_type),
        properties=HasAnnotationEdge(
            score=value_expression(None, logical_type=NullableType(FLOAT))
        ),
    ),
    name="celltypist_has_annotation",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The celltypist_annotations relation fulfils the HAS_ANNOTATION use as "
                "the link from a marker gene to a cell type it marks: each row supplies "
                "one edge, keyed by the gene and the annotation.",
                limitations=(Limitation("The edge carries no score."),),
            ),
            claims=(Claim("One marker row produces one edge."),),
        ),
    ),
)
