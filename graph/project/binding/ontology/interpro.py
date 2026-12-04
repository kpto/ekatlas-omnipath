"""Bind the family entries to the ontology term record."""

from ekatlas import (
    STR, BindingOptions, Claim, Limitation, Meaning, NodeValues, NullableType,
    Purpose, node_binding, value_expression,
    BOOL,
)

from project.graph.ontology.node import OntologyTermNode
from project.relation.source.interpro_entries.entries import InterproEntryRows


entries = InterproEntryRows.row_source()


interpro_term_binding = node_binding(
    target=OntologyTermNode,
    rows=entries,
    bind=lambda row: NodeValues(
        build_key=value_expression("OBO:").append(row.id.alter_rows().drop_null()),
        properties=OntologyTermNode(
            name=row.short_name,
            parent_id=value_expression(None, logical_type=NullableType(STR)),
            generic_slim=value_expression(None, logical_type=NullableType(BOOL)),
        ),
    ),
    name="interpro_term",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The interpro_entries relation fulfils the term use as one family the "
                "resource defines: each row supplies one record, keyed by the identifier.",
                limitations=(Limitation("The record states no parent, because the document's hierarchy is not read."),),
            ),
            claims=(Claim("One entry row yields one term record."),),
        ),
    ),
)
