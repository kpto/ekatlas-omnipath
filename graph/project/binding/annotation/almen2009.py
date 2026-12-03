"""Bind the protein-classification rows to the annotation record."""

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
from project.relation.source.almen2009.classes import Almen2009Rows


rows = Almen2009Rows.row_source()


almen2009_annotation_binding = node_binding(
    target=AnnotationNode,
    rows=rows,
    bind=lambda row: NodeValues(
        build_key=value_expression("ALMEN2009:").append(
            row.ipi_accession.alter_rows().drop_null()
        ),
        properties=AnnotationNode(
            label=value_expression("protein class"),
            value=row.main_class,
            source=value_expression("Almen 2009"),
            term=value_expression(None, logical_type=NullableType(STR)),
        ),
    ),
    name="almen2009_annotation",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The almen2009_rows relation fulfils the annotation use as the class a "
                "protein belongs to: each row supplies one annotation, keyed by the "
                "protein's identifier, carrying the main class.",
                limitations=(
                    Limitation(
                        "The value is the resource's main class; the numeric class code "
                        "and the topology predictions are not carried."
                    ),
                ),
            ),
            claims=(Claim("One classification row produces one annotation node."),),
        ),
    ),
)
