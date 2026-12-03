"""Bind the classified genes to the HAS_ANNOTATION edge."""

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
from project.relation.derived.zhong2015_annotations.relation import (
    Zhong2015Annotations,
)


rows = Zhong2015Annotations.row_source()


zhong2015_has_annotation_binding = edge_binding(
    target=HasAnnotationEdge,
    rows=rows,
    bind=lambda row: EdgeValues(
        build_key=value_expression("HGNC:")
        .append(row.symbol)
        .append("::HAS_ANNOTATION::ZHONG2015:")
        .append(row.symbol)
        .append("::")
        .append(row.cam_type),
        source_build_key=value_expression("HGNC:").append(row.symbol),
        target_build_key=value_expression("ZHONG2015:")
        .append(row.symbol)
        .append("::")
        .append(row.cam_type),
        properties=HasAnnotationEdge(
            score=value_expression(None, logical_type=NullableType(FLOAT))
        ),
    ),
    name="zhong2015_has_annotation",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The zhong2015_annotations relation fulfils the HAS_ANNOTATION use as "
                "the link from a gene to the class a census places it in: each row "
                "supplies one edge, keyed by the gene and the annotation.",
                limitations=(Limitation("The edge carries no score."),),
            ),
            claims=(Claim("One classified-gene row produces one edge."),),
        ),
    ),
)
