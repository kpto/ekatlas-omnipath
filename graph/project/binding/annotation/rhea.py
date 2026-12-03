"""Bind the reaction participants to the annotation record."""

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
from project.relation.derived.rhea_annotations.relation import RheaAnnotations


rows = RheaAnnotations.row_source()


rhea_annotation_binding = node_binding(
    target=AnnotationNode,
    rows=rows,
    bind=lambda row: NodeValues(
        build_key=value_expression("RHEA:")
        .append(row.uniprot_id)
        .append("::")
        .append(row.rhea_id)
        .append("::")
        .append(row.direction),
        properties=AnnotationNode(
            label=value_expression("rhea reaction"),
            value=row.rhea_id.append(" (").append(row.direction).append(")"),
            source=value_expression("Rhea"),
            term=value_expression(None, logical_type=NullableType(STR)),
        ),
    ),
    name="rhea_annotation",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The rhea_annotations relation fulfils the annotation use as one "
                "reaction the resource places a protein in: each row supplies one "
                "annotation, keyed by the protein, the reaction and its direction, "
                "carrying the reaction and its direction.",
                limitations=(
                    Limitation(
                        "The reaction is carried as the resource's own identifier and "
                        "is not resolved onto a vocabulary the graph publishes."
                    ),
                ),
            ),
            claims=(Claim("One participant row produces one annotation node."),),
        ),
    ),
)
