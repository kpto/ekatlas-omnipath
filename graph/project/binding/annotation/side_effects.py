"""Bind the side-effect rows to the annotation record."""

from ekatlas import (
    BindingOptions,
    Claim,
    Limitation,
    Meaning,
    NodeValues,
    Purpose,
    node_binding,
    value_expression,
)

from project.graph.annotation.node import AnnotationNode
from project.relation.source.sider.side_effects import SiderSideEffects


rows = SiderSideEffects.row_source()


side_effect_binding = node_binding(
    target=AnnotationNode,
    rows=rows,
    bind=lambda row: NodeValues(
        build_key=value_expression("SIDER:")
        .append(row.stitch_flat.alter_rows().drop_null())
        .append("::")
        .append(row.meddra_id.alter_rows().drop_null()),
        properties=AnnotationNode(
            label=value_expression("side effect"),
            value=row.side_effect_name,
            source=value_expression("SIDER"),
            term=row.meddra_id.alter_rows().drop_null(),
        ),
    ),
    name="sider_side_effect_annotation",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The side_effects relation fulfils the annotation use as one thing the "
                "resource records about a drug: each row supplies one annotation, keyed "
                "by the drug and the side effect's identifier, covering every preferred "
                "term the resource states.",
                limitations=(
                    Limitation(
                        "The annotation states the effect's name and no frequency, "
                        "severity or reference."
                    ),
                ),
            ),
            claims=(Claim("One side-effect row produces one annotation node."),),
        ),
    ),
)
