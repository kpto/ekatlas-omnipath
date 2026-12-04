"""Bind the motif classes to the ontology term record."""

from ekatlas import (
    STR, BindingOptions, Claim, Limitation, Meaning, NodeValues, NullableType,
    Purpose, node_binding, value_expression,
    BOOL,
)

from project.graph.ontology.node import OntologyTermNode
from project.relation.source.elm_class.classes import ElmClasses


rows = ElmClasses.row_source()


elm_term_binding = node_binding(
    target=OntologyTermNode,
    rows=rows,
    bind=lambda row: NodeValues(
        build_key=value_expression("OBO:").append(
            row.elm_identifier.alter_rows().drop_null()
        ),
        properties=OntologyTermNode(
            name=row.functional_site_name,
            parent_id=value_expression(None, logical_type=NullableType(STR)),
            generic_slim=value_expression(None, logical_type=NullableType(BOOL)),
        ),
    ),
    name="elm_term",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The elm_classes relation fulfils the term use as one motif class: each "
                "row supplies one record, keyed by the class identifier.",
                limitations=(Limitation("The record states no parent, because the index states none."),),
            ),
            claims=(Claim("One class row yields one term record."),),
        ),
    ),
)
