"""Bind the resource's RNA associations to the HAS_ANNOTATION edge."""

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
from project.relation.derived.lncdisease_annotations.relation import (
    LncdiseaseAnnotations,
)


rows = LncdiseaseAnnotations.row_source()


lncdisease_has_annotation_binding = edge_binding(
    target=HasAnnotationEdge,
    rows=rows,
    bind=lambda row: EdgeValues(
        build_key=value_expression("HGNC:")
        .append(row.gene)
        .append("::HAS_ANNOTATION::LNCDISEASE:")
        .append(row.gene)
        .append("::")
        .append(row.lncrna)
        .append("::")
        .append(row.interaction_type),
        source_build_key=value_expression("HGNC:").append(row.gene),
        target_build_key=value_expression("LNCDISEASE:")
        .append(row.gene)
        .append("::")
        .append(row.lncrna)
        .append("::")
        .append(row.interaction_type),
        properties=HasAnnotationEdge(
            score=value_expression(None, logical_type=NullableType(FLOAT))
        ),
    ),
    name="lncdisease_has_annotation",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The lncdisease_annotations relation fulfils the HAS_ANNOTATION use as "
                "the link from a human gene to a long non-coding RNA the resource "
                "associates with it: each row supplies one edge, keyed by the gene and "
                "the annotation.",
                limitations=(Limitation("The edge carries no score."),),
            ),
            claims=(Claim("One association row produces one edge."),),
        ),
    ),
)
