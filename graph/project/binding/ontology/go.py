"""Bind the ontology's terms to the ontology term record."""

from ekatlas import (
    BindingOptions, Claim, Limitation, Meaning, NodeValues, Purpose, node_binding,
    value_expression,
)

from project.graph.ontology.node import OntologyTermNode
from project.relation.source.go_ontology.terms import GoTerms


terms = GoTerms.row_source()


go_term_binding = node_binding(
    target=OntologyTermNode,
    rows=terms,
    bind=lambda row: NodeValues(
        build_key=value_expression("OBO:").append(row.term_id.alter_rows().drop_null()),
        properties=OntologyTermNode(name=row.term_name, parent_id=row.parent_id),
    ),
    name="go_term",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The go_terms relation fulfils the term use as one term the vocabulary "
                "defines: each row supplies one record, keyed by the identifier.",
                limitations=(Limitation("A term with no parent still supplies a record."),),
            ),
            claims=(Claim("One term row yields one term record."),),
        ),
    ),
)
