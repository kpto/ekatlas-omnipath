"""Bind the kinase rows to the annotation record."""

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
from project.relation.source.kinome.kinases import KinomeRows


rows = KinomeRows.row_source()


kinome_annotation_binding = node_binding(
    target=AnnotationNode,
    rows=rows,
    bind=lambda row: NodeValues(
        build_key=value_expression("KINOME:").append(
            row.name.alter_rows().drop_null()
        ),
        properties=AnnotationNode(
            label=value_expression("kinase classification"),
            value=row.group.default_to("")
            .append(" / ")
            .append(row.family.default_to("")),
            source=value_expression("Kinome"),
            term=value_expression(None, logical_type=NullableType(STR)),
        ),
    ),
    name="kinome_annotation",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The kinome_rows relation fulfils the annotation use as the family a "
                "kinase belongs to: each row supplies one annotation, keyed by the "
                "symbol, carrying the group and family the resource assigns.",
                limitations=(
                    Limitation(
                        "The value joins the group and family; the resource states no "
                        "vocabulary for either, so the annotation carries no term."
                    ),
                ),
            ),
            claims=(Claim("One kinase row produces one annotation node."),),
        ),
    ),
)
