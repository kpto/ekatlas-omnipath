"""Bind the cargo rows to the annotation record."""

from ekatlas import (
    STR, BindingOptions, Claim, Limitation, Meaning, NodeValues, NullableType,
    Purpose, node_binding, value_expression,
)

from project.graph.annotation.node import AnnotationNode
from project.relation.source.exocarta.cargo import ExoCartaCargo


cargo = ExoCartaCargo.row_source()


exocarta_annotation_binding = node_binding(
    target=AnnotationNode,
    rows=cargo,
    bind=lambda row: NodeValues(
        build_key=value_expression("EXOCARTA:")
        .append(row.gene_symbol.alter_rows().drop_null())
        .append("::")
        .append(row.content_type.alter_rows().drop_null()),
        properties=AnnotationNode(
            label=value_expression("vesicle cargo"),
            value=row.content_type,
            source=value_expression("ExoCarta"),
            term=value_expression(None, logical_type=NullableType(STR)),
        ),
    ),
    name="exocarta_cargo_annotation",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The cargo relation fulfils the annotation use as one thing the "
                "resource reports about a gene: each row supplies one annotation, keyed "
                "by the gene and the kind of substance, covering every human row the "
                "file states.",
                limitations=(
                    Limitation(
                        "The kind of substance is the resource's own word and is stated "
                        "in no vocabulary, so the annotation carries no term."
                    ),
                ),
            ),
            claims=(Claim("One cargo row produces one annotation node."),),
        ),
    ),
)
