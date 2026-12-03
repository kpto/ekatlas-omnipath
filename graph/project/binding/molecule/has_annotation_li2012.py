"""Bind the predicted-site rows to the HAS_ANNOTATION edge."""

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
from project.relation.derived.li2012_annotations.relation import Li2012Annotations


rows = Li2012Annotations.row_source()


li2012_has_annotation_binding = edge_binding(
    target=HasAnnotationEdge,
    rows=rows,
    bind=lambda row: EdgeValues(
        build_key=value_expression("UNIPROT:")
        .append(row.substrate)
        .append("::HAS_ANNOTATION::LI2012:")
        .append(row.substrate)
        .append("::")
        .append(row.position)
        .append("::")
        .append(row.writer),
        source_build_key=value_expression("UNIPROT:").append(row.substrate),
        target_build_key=value_expression("LI2012:")
        .append(row.substrate)
        .append("::")
        .append(row.position)
        .append("::")
        .append(row.writer),
        properties=HasAnnotationEdge(
            score=value_expression(None, logical_type=NullableType(FLOAT))
        ),
    ),
    name="li2012_has_annotation",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The li2012_annotations relation fulfils the HAS_ANNOTATION use as the "
                "link from a substrate to a writer the resource predicts for it: each "
                "row supplies one edge, keyed by the substrate and the annotation.",
                limitations=(Limitation("The edge carries no score."),),
            ),
            claims=(Claim("One predicted-site row produces one edge."),),
        ),
    ),
)
