"""Bind the cargo rows to the annotation record."""

from ekatlas import (
    STR, BindingOptions, Claim, Limitation, Meaning, NodeValues, NullableType,
    Purpose, node_binding, value_expression,
)

from project.graph.annotation.node import AnnotationNode
from project.relation.derived.vesiclepedia_cargo.relation import (
    VesiclepediaCargoClaims,
)


cargo = VesiclepediaCargoClaims.row_source()


vesiclepedia_annotation_binding = node_binding(
    target=AnnotationNode,
    rows=cargo,
    bind=lambda row: NodeValues(
        build_key=value_expression("VESICLEPEDIA:")
        .append(row.gene_symbol)
        .append("::")
        .append(row.content_type),
        properties=AnnotationNode(
            label=value_expression("vesicle cargo"),
            value=row.content_type,
            source=value_expression("Vesiclepedia"),
            term=value_expression(None, logical_type=NullableType(STR)),
        ),
    ),
    name="vesiclepedia_cargo_annotation",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The vesiclepedia_cargo_claims relation fulfils the annotation use as one thing the "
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
