"""Bind the census's assessed genes to the HAS_ANNOTATION edge."""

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
from project.relation.derived.lambert_tf_annotations.relation import (
    LambertTfAnnotations,
)


rows = LambertTfAnnotations.row_source()


lambert_has_annotation_binding = edge_binding(
    target=HasAnnotationEdge,
    rows=rows,
    bind=lambda row: EdgeValues(
        build_key=value_expression("HGNC:")
        .append(row.name)
        .append("::HAS_ANNOTATION::LAMBERT2018:")
        .append(row.name)
        .append("::")
        .append(row.dbd),
        source_build_key=value_expression("HGNC:").append(row.name),
        target_build_key=value_expression("LAMBERT2018:")
        .append(row.name)
        .append("::")
        .append(row.dbd),
        properties=HasAnnotationEdge(
            score=value_expression(None, logical_type=NullableType(FLOAT))
        ),
    ),
    name="lambert_has_annotation",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The lambert_tf_annotations relation fulfils the HAS_ANNOTATION use as "
                "the link from a gene to the transcription-factor class a census places "
                "it in: each row supplies one edge, keyed by the gene and the "
                "annotation.",
                limitations=(Limitation("The edge carries no score."),),
            ),
            claims=(Claim("One assessed gene produces one edge."),),
        ),
    ),
)
