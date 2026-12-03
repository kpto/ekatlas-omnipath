"""Bind the resource's kinase classification to the annotation record."""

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
from project.relation.derived.kinclass_annotations.relation import (
    KinclassAnnotations,
)


rows = KinclassAnnotations.row_source()


kinclass_annotation_binding = node_binding(
    target=AnnotationNode,
    rows=rows,
    bind=lambda row: NodeValues(
        build_key=value_expression("KINCLASS:")
        .append(row.name)
        .append("::")
        .append(row.group)
        .append("::")
        .append(row.family),
        properties=AnnotationNode(
            label=value_expression("kinase family"),
            value=row.family,
            source=value_expression("kinase.com"),
            term=value_expression(None, logical_type=NullableType(STR)),
        ),
    ),
    name="kinclass_annotation",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The kinclass_annotations relation fulfils the annotation use as one "
                "family a resource places a kinase in: each row supplies one annotation, "
                "keyed by the kinase, its group and its family, carrying the family.",
                limitations=(
                    Limitation(
                        "The family is the resource's own class and is carried as the "
                        "annotation's value, not resolved onto a vocabulary."
                    ),
                ),
            ),
            claims=(Claim("One classified kinase produces one annotation node."),),
        ),
    ),
)
