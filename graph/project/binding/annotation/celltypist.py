"""Bind the atlas's cell-type markers to the annotation record."""

from ekatlas import (
    STR,
    BindingOptions,
    Claim,
    Limitation,
    Meaning,
    NodeValues,
    NullableType,
    Purpose,
    node_binding,
    value_expression,
)

from project.graph.annotation.node import AnnotationNode
from project.relation.derived.celltypist_annotations.relation import (
    CelltypistAnnotations,
)


rows = CelltypistAnnotations.row_source()


celltypist_annotation_binding = node_binding(
    target=AnnotationNode,
    rows=rows,
    bind=lambda row: NodeValues(
        build_key=value_expression("CELLTYPIST:")
        .append(row.marker)
        .append("::")
        .append(row.cell_type),
        properties=AnnotationNode(
            label=value_expression("cell type marker"),
            value=row.cell_type,
            source=value_expression("CellTypist"),
            term=value_expression(None, logical_type=NullableType(STR)),
        ),
    ),
    name="celltypist_annotation",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The celltypist_annotations relation fulfils the annotation use as one "
                "cell type a marker gene marks: each row supplies one annotation, keyed "
                "by the gene and the cell type, carrying the cell type's name.",
                limitations=(
                    Limitation(
                        "The cell type is carried as the atlas's name; its ontology "
                        "identifier is not resolved, because the graph does not publish "
                        "that vocabulary."
                    ),
                ),
            ),
            claims=(Claim("One marker row produces one annotation node."),),
        ),
    ),
)
