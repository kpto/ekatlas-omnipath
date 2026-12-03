"""Bind the cancer-driver rows to the annotation record."""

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
from project.relation.source.intogen.genes import IntogenGenes


rows = IntogenGenes.row_source()


intogen_annotation_binding = node_binding(
    target=AnnotationNode,
    rows=rows,
    bind=lambda row: NodeValues(
        build_key=value_expression("INTOGEN:")
        .append(row.symbol.alter_rows().drop_null())
        .append("::")
        .append(row.cancer_type.default_to(""))
        .append("::")
        .append(row.role.default_to("")),
        properties=AnnotationNode(
            label=value_expression("cancer driver"),
            value=row.cancer_type,
            source=value_expression("IntOGen"),
            term=value_expression(None, logical_type=NullableType(STR)),
        ),
    ),
    name="intogen_annotation",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The intogen_genes relation fulfils the annotation use as one cancer "
                "the resource reports a gene as a driver in: each row supplies one "
                "annotation, keyed by the gene, the cancer type and the role, carrying "
                "the cancer type.",
                limitations=(
                    Limitation(
                        "The value is the cancer type; the driver role is carried in "
                        "the annotation's key and in the relation, not the value."
                    ),
                ),
            ),
            claims=(Claim("One compendium row produces one annotation node."),),
        ),
    ),
)
