"""Bind the adverse-reaction rows to the annotation record."""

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
from project.relation.source.adrecs.drug_adr import AdrecsDrugAdr


rows = AdrecsDrugAdr.row_source()


adrecs_annotation_binding = node_binding(
    target=AnnotationNode,
    rows=rows,
    bind=lambda row: NodeValues(
        build_key=value_expression("ADRECS:")
        .append(row.drug_id.alter_rows().drop_null())
        .append("::")
        .append(row.adr_id.alter_rows().drop_null()),
        properties=AnnotationNode(
            label=value_expression("adverse reaction"),
            value=row.adr_term,
            source=value_expression("ADReCS"),
            term=value_expression(None, logical_type=NullableType(STR)),
        ),
    ),
    name="adrecs_annotation",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The adrecs_drug_adr relation fulfils the annotation use as one "
                "adverse-reaction term the resource records for a drug: each row "
                "supplies one annotation, keyed by the drug and the term, carrying the "
                "term's name.",
                limitations=(
                    Limitation(
                        "The term is the resource's own vocabulary, which the graph "
                        "does not publish, so the annotation carries no term "
                        "identifier."
                    ),
                ),
            ),
            claims=(Claim("One adverse-reaction row produces one annotation node."),),
        ),
    ),
)
