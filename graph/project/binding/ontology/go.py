"""Bind the ontology's terms to the ontology term record."""

from ekatlas import (
    BindingOptions, Claim, Limitation, Meaning, NodeValues, Purpose, node_binding,
    value_expression,
)

from project.graph.ontology.node import OntologyTermNode
from project.relation.derived.go_slim_membership.relation import GoSlimMembership


terms = GoSlimMembership.row_source()


go_term_binding = node_binding(
    target=OntologyTermNode,
    rows=terms,
    bind=lambda row: NodeValues(
        build_key=value_expression("OBO:").append(row.term_id.alter_rows().drop_null()),
        properties=OntologyTermNode(
            name=row.term_name,
            parent_id=row.parent_id,
            generic_slim=row.generic_slim,
        ),
    ),
    name="go_term",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The go_slim_membership relation fulfils the term use as one term the "
                "vocabulary defines: each row supplies one record, keyed by the "
                "identifier, covering every term once and stating whether the generic "
                "slim selects it.",
                limitations=(
                    Limitation(
                        "A term with no parent still supplies a record; the slim's "
                        "selection is carried as a flag and not as a separate term."
                    ),
                ),
            ),
            claims=(Claim("One term row yields one term record."),),
        ),
    ),
)
