"""Bind the census's assessed genes to the annotation record."""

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
from project.relation.derived.lambert_tf_annotations.relation import (
    LambertTfAnnotations,
)


rows = LambertTfAnnotations.row_source()


lambert_annotation_binding = node_binding(
    target=AnnotationNode,
    rows=rows,
    bind=lambda row: NodeValues(
        build_key=value_expression("LAMBERT2018:")
        .append(row.name)
        .append("::")
        .append(row.dbd),
        properties=AnnotationNode(
            label=value_expression("transcription factor"),
            value=row.dbd,
            source=value_expression("Lambert 2018"),
            term=value_expression(None, logical_type=NullableType(STR)),
        ),
    ),
    name="lambert_annotation",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The lambert_tf_annotations relation fulfils the annotation use as one "
                "gene a census places among transcription factors: each row supplies one "
                "annotation, keyed by the gene and its DNA-binding domain, carrying the "
                "domain.",
                limitations=(
                    Limitation(
                        "The domain is the census's own class and is carried as the "
                        "annotation's value, not resolved onto a vocabulary."
                    ),
                ),
            ),
            claims=(Claim("One assessed gene produces one annotation node."),),
        ),
    ),
)
