"""Bind the predicted writer rows to the annotation record."""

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
from project.relation.derived.li2012_annotations.relation import Li2012Annotations


rows = Li2012Annotations.row_source()


li2012_annotation_binding = node_binding(
    target=AnnotationNode,
    rows=rows,
    bind=lambda row: NodeValues(
        build_key=value_expression("LI2012:")
        .append(row.substrate)
        .append("::")
        .append(row.position)
        .append("::")
        .append(row.writer),
        properties=AnnotationNode(
            label=value_expression("phosphotyrosine writer"),
            value=row.writer,
            source=value_expression("Li 2012"),
            term=value_expression(None, logical_type=NullableType(STR)),
        ),
    ),
    name="li2012_annotation",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The li2012_annotations relation fulfils the annotation use as one "
                "writer the resource predicts for a substrate position: each row "
                "supplies one annotation, keyed by the substrate, position and writer, "
                "carrying the predicted writer.",
                limitations=(
                    Limitation(
                        "The writer is the resource's own word and is carried as the "
                        "annotation's value, not resolved onto a gene or a vocabulary."
                    ),
                ),
            ),
            claims=(Claim("One predicted-site row produces one annotation node."),),
        ),
    ),
)
