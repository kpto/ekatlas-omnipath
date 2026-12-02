"""Bind the cell-type marker rows to the annotation record."""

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
from project.relation.source.panglaodb.markers import PanglaodbRows


rows = PanglaodbRows.row_source()


panglaodb_annotation_binding = node_binding(
    target=AnnotationNode,
    rows=rows,
    bind=lambda row: NodeValues(
        build_key=value_expression("PANGLAO:")
        .append(row.official_gene_symbol.alter_rows().drop_null())
        .append("::")
        .append(row.cell_type.alter_rows().drop_null()),
        properties=AnnotationNode(
            label=value_expression("cell type marker"),
            value=row.cell_type,
            source=value_expression("PanglaoDB"),
            term=value_expression(None, logical_type=NullableType(STR)),
        ),
    ),
    name="panglaodb_annotation",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The panglaodb_rows relation fulfils the annotation use as one cell type "
                "a gene is marked for: each row supplies one annotation, keyed by the "
                "gene and the cell type, covering every human marker the resource "
                "states.",
                limitations=(
                    Limitation(
                        "The cell type is the resource's own name and is stated in no "
                        "vocabulary, so the annotation carries no term; the specificity "
                        "and organ are not carried."
                    ),
                ),
            ),
            claims=(Claim("One marker row produces one annotation node."),),
        ),
    ),
)
