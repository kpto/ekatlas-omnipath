"""Bind the matrisome rows to the annotation record."""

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
from project.relation.source.matrisome.genes import MatrisomeRows


rows = MatrisomeRows.row_source()


matrisome_annotation_binding = node_binding(
    target=AnnotationNode,
    rows=rows,
    bind=lambda row: NodeValues(
        build_key=value_expression("MATRISOME:").append(
            row.gene_symbol.alter_rows().drop_null()
        ),
        properties=AnnotationNode(
            label=value_expression("matrisome"),
            value=row.division.default_to("")
            .append(" / ")
            .append(row.category.default_to("")),
            source=value_expression("Matrisome"),
            term=value_expression(None, logical_type=NullableType(STR)),
        ),
    ),
    name="matrisome_annotation",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The matrisome_rows relation fulfils the annotation use as the part of "
                "the matrix a gene belongs to: each row supplies one annotation, keyed "
                "by the symbol, carrying the division and category the resource "
                "assigns.",
                limitations=(
                    Limitation(
                        "The value joins the division and category; the resource states "
                        "no vocabulary for either, so the annotation carries no term."
                    ),
                ),
            ),
            claims=(Claim("One matrisome row produces one annotation node."),),
        ),
    ),
)
