"""Bind the database's entries to the annotation record."""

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
from project.relation.source.topdb.entries import TopdbEntries


rows = TopdbEntries.row_source()


topdb_annotation_binding = node_binding(
    target=AnnotationNode,
    rows=rows,
    bind=lambda row: NodeValues(
        build_key=value_expression("TOPDB:").append(
            row.ID.alter_rows().drop_null()
        ),
        properties=AnnotationNode(
            label=value_expression("membrane topology"),
            value=row.type,
            source=value_expression("TOPDB"),
            term=value_expression(None, logical_type=NullableType(STR)),
        ),
    ),
    name="topdb_annotation",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The topdb_entries relation fulfils the annotation use as the "
                "topology the database states for a protein: each row supplies one "
                "annotation, keyed by the entry's name, carrying the topology class.",
                limitations=(
                    Limitation(
                        "The topology is the database's own class and is carried as "
                        "the annotation's value, not resolved onto a vocabulary."
                    ),
                ),
            ),
            claims=(Claim("One entry row produces one annotation node."),),
        ),
    ),
)
