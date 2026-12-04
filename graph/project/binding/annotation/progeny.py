"""Bind the resource's pathway weights to the annotation record."""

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
from project.relation.source.progeny.model import ProgenyRows


rows = ProgenyRows.row_source()


progeny_annotation_binding = node_binding(
    target=AnnotationNode,
    rows=rows,
    bind=lambda row: NodeValues(
        build_key=value_expression("PROGENY:")
        .append(row.gene.alter_rows().drop_null())
        .append("::")
        .append(row.pathway.alter_rows().drop_null()),
        properties=AnnotationNode(
            label=value_expression("pathway weight"),
            value=row.pathway,
            source=value_expression("PROGENy"),
            term=value_expression(None, logical_type=NullableType(STR)),
        ),
    ),
    name="progeny_annotation",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The progeny_rows relation fulfils the annotation use as the weight "
                "the resource states for a gene in a pathway: each row supplies one "
                "annotation, keyed by the gene and the pathway, carrying the pathway's "
                "name.",
                limitations=(
                    Limitation(
                        "The pathway is the resource's own signature and is carried as "
                        "the annotation's value, not resolved onto a pathway record."
                    ),
                ),
            ),
            claims=(Claim("One gene and pathway row produces one annotation node."),),
        ),
    ),
)
