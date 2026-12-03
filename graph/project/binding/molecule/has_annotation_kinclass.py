"""Bind the resource's kinase classification to the HAS_ANNOTATION edge."""

from ekatlas import (
    FLOAT,
    BindingOptions,
    Claim,
    EdgeValues,
    Limitation,
    Meaning,
    NullableType,
    Purpose,
    edge_binding,
    value_expression,
)

from project.graph.molecule.has_annotation__annotation import HasAnnotationEdge
from project.relation.derived.kinclass_annotations.relation import (
    KinclassAnnotations,
)


rows = KinclassAnnotations.row_source()


kinclass_has_annotation_binding = edge_binding(
    target=HasAnnotationEdge,
    rows=rows,
    bind=lambda row: EdgeValues(
        build_key=value_expression("HGNC:")
        .append(row.name)
        .append("::HAS_ANNOTATION::KINCLASS:")
        .append(row.name)
        .append("::")
        .append(row.group)
        .append("::")
        .append(row.family),
        source_build_key=value_expression("HGNC:").append(row.name),
        target_build_key=value_expression("KINCLASS:")
        .append(row.name)
        .append("::")
        .append(row.group)
        .append("::")
        .append(row.family),
        properties=HasAnnotationEdge(
            score=value_expression(None, logical_type=NullableType(FLOAT))
        ),
    ),
    name="kinclass_has_annotation",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The kinclass_annotations relation fulfils the HAS_ANNOTATION use as the "
                "link from a kinase to the family a resource places it in: each row "
                "supplies one edge, keyed by the kinase and the annotation.",
                limitations=(Limitation("The edge carries no score."),),
            ),
            claims=(Claim("One classified kinase produces one edge."),),
        ),
    ),
)
