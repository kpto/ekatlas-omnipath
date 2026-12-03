"""Bind the kinase rows to the HAS_ANNOTATION edge."""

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
from project.relation.source.kinome.kinases import KinomeRows


rows = KinomeRows.row_source()


kinome_has_annotation_binding = edge_binding(
    target=HasAnnotationEdge,
    rows=rows,
    bind=lambda row: EdgeValues(
        build_key=value_expression("HGNC:")
        .append(row.name.alter_rows().drop_null())
        .append("::HAS_ANNOTATION::KINOME:")
        .append(row.name.alter_rows().drop_null()),
        source_build_key=value_expression("HGNC:").append(
            row.name.alter_rows().drop_null()
        ),
        target_build_key=value_expression("KINOME:").append(
            row.name.alter_rows().drop_null()
        ),
        properties=HasAnnotationEdge(
            score=value_expression(None, logical_type=NullableType(FLOAT))
        ),
    ),
    name="kinome_has_annotation",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The kinome_rows relation fulfils the HAS_ANNOTATION use as the link "
                "from a gene to its kinase classification: each row supplies one edge, "
                "keyed by the symbol and the annotation.",
                limitations=(Limitation("The edge carries no score."),),
            ),
            claims=(Claim("One kinase row produces one HAS_ANNOTATION edge."),),
        ),
    ),
)
