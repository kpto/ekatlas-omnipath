"""Bind the adverse-reaction rows to the HAS_ANNOTATION edge."""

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
from project.relation.source.adrecs.drug_adr import AdrecsDrugAdr


rows = AdrecsDrugAdr.row_source()


adrecs_has_annotation_binding = edge_binding(
    target=HasAnnotationEdge,
    rows=rows,
    bind=lambda row: EdgeValues(
        build_key=value_expression("BADD:")
        .append(row.drug_id.alter_rows().drop_null())
        .append("::HAS_ANNOTATION::ADRECS:")
        .append(row.drug_id.alter_rows().drop_null())
        .append("::")
        .append(row.adr_id.alter_rows().drop_null()),
        source_build_key=value_expression("BADD:").append(
            row.drug_id.alter_rows().drop_null()
        ),
        target_build_key=value_expression("ADRECS:")
        .append(row.drug_id.alter_rows().drop_null())
        .append("::")
        .append(row.adr_id.alter_rows().drop_null()),
        properties=HasAnnotationEdge(
            score=value_expression(None, logical_type=NullableType(FLOAT))
        ),
    ),
    name="adrecs_has_annotation",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The adrecs_drug_adr relation fulfils the HAS_ANNOTATION use as the "
                "link from a drug to an adverse reaction the resource records: each "
                "row supplies one edge, keyed by the drug and the annotation.",
                limitations=(Limitation("The edge carries no score."),),
            ),
            claims=(Claim("One adverse-reaction row produces one HAS_ANNOTATION edge."),),
        ),
    ),
)
