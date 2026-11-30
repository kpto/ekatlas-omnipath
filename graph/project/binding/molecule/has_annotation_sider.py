"""Bind the side-effect rows to the HAS_ANNOTATION edge."""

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
from project.relation.source.sider.side_effects import SiderSideEffects


rows = SiderSideEffects.row_source()


sider_has_annotation_binding = edge_binding(
    target=HasAnnotationEdge,
    rows=rows,
    bind=lambda row: EdgeValues(
        build_key=value_expression("PUBCHEM:CID:")
        .append(row.stitch_flat.alter_rows().drop_null().replace("CID", ""))
        .append("::HAS_ANNOTATION::SIDER:")
        .append(row.stitch_flat.alter_rows().drop_null())
        .append("::")
        .append(row.meddra_id.alter_rows().drop_null()),
        source_build_key=value_expression("PUBCHEM:CID:").append(
            row.stitch_flat.alter_rows().drop_null().replace("CID", "")
        ),
        target_build_key=value_expression("SIDER:")
        .append(row.stitch_flat.alter_rows().drop_null())
        .append("::")
        .append(row.meddra_id.alter_rows().drop_null()),
        properties=HasAnnotationEdge(
            score=value_expression(None, logical_type=NullableType(FLOAT))
        ),
    ),
    name="sider_has_annotation",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The side_effects relation fulfils the HAS_ANNOTATION use as the link "
                "from a drug to a side effect recorded for it: each row supplies one "
                "edge, keyed by the drug and the effect's identifier, covering every "
                "preferred term the resource states.",
                limitations=(
                    Limitation(
                        "The edge states that the resource records the effect for the "
                        "drug; it states no frequency and no severity."
                    ),
                ),
            ),
            claims=(Claim("One side-effect row produces one edge."),),
        ),
    ),
)
