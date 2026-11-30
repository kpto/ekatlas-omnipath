"""Bind the association rows to the annotation record."""

from ekatlas import (
    STR,
    NullableType,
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
from project.relation.source.disgenet.gene_disease import DisgenetAssociations


associations = DisgenetAssociations.row_source()


annotation_binding = node_binding(
    target=AnnotationNode,
    rows=associations,
    bind=lambda row: NodeValues(
        build_key=value_expression("DISGENET:")
        .append(row.diseaseid.alter_rows().drop_null())
        .append("::")
        .append(row.geneid.alter_rows().drop_null())
        .append("::")
        .append(row.source.alter_rows().drop_null()),
        properties=AnnotationNode(
            label=value_expression("disease"),
            value=row.diseasename,
            source=row.source,
            term=value_expression(None, logical_type=NullableType(STR)),
        ),
    ),
    name="disgenet_disease_annotation",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The gene_disease relation fulfils the annotation use as one thing the "
                "source asserts about a molecule: each row supplies one annotation, "
                "keyed by the disease, the molecule and the curation, covering every "
                "association the source states.",
                limitations=(
                    Limitation(
                        "The source states the number of references, not their "
                        "identifiers, so the annotation carries no reference a consumer "
                        "can follow."
                    ),
                ),
            ),
            claims=(Claim("One association row produces one annotation node."),),
        ),
    ),
)
