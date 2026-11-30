"""Bind the expression rows to the annotation record."""

from ekatlas import (
    STR,
    NullableType,
    BindingOptions, Claim, Limitation, Meaning, NodeValues, Purpose,
    node_binding, value_expression,
)

from project.graph.annotation.node import AnnotationNode
from project.relation.source.proteinatlas.expression import ProteinAtlasExpression


rows = ProteinAtlasExpression.row_source()


expression_annotation_binding = node_binding(
    target=AnnotationNode,
    rows=rows,
    bind=lambda row: NodeValues(
        build_key=value_expression("PROTEINATLAS:")
        .append(row.gene.alter_rows().drop_null())
        .append("::")
        .append(row.tissue.alter_rows().drop_null())
        .append("::")
        .append(row.cell_type.alter_rows().drop_null()),
        properties=AnnotationNode(
            label=value_expression("expression"),
            value=row.tissue,
            source=value_expression("ProteinAtlas"),
            term=value_expression(None, logical_type=NullableType(STR)),
        ),
    ),
    name="proteinatlas_expression_annotation",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The expression relation fulfils the annotation use as one thing the atlas records about a gene: each row supplies one annotation, keyed by the gene, the tissue and the cell type, covering every row the atlas states.",
                limitations=(
                    Limitation("The row's level and reliability are not read, so the annotation states where, not how much."),
                ),
            ),
            claims=(Claim("One expression row produces one annotation node."),),
        ),
    ),
)
