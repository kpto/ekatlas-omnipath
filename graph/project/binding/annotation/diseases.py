"""Bind the gene-disease rows to the annotation record."""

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
from project.relation.source.diseases.associations import DiseasesRows


rows = DiseasesRows.row_source()


diseases_annotation_binding = node_binding(
    target=AnnotationNode,
    rows=rows,
    bind=lambda row: NodeValues(
        build_key=value_expression("JENSENLAB:")
        .append(row.gene_symbol.alter_rows().drop_null())
        .append("::")
        .append(row.disease_id.alter_rows().drop_null()),
        properties=AnnotationNode(
            label=value_expression("disease association"),
            value=row.disease_name,
            source=value_expression("Jensen lab"),
            term=value_expression(None, logical_type=NullableType(STR)),
        ),
    ),
    name="diseases_annotation",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The diseases_rows relation fulfils the annotation use as one disease a "
                "gene is associated with: each row supplies one annotation, keyed by the "
                "gene and the disease identifier, covering every association the "
                "resource states.",
                limitations=(
                    Limitation(
                        "The disease identifier belongs to a vocabulary the graph does "
                        "not publish, so the annotation carries no term; the evidence "
                        "source and score are not carried."
                    ),
                ),
            ),
            claims=(Claim("One association row produces one annotation node."),),
        ),
    ),
)
