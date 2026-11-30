"""Bind the side-effect vocabulary to the ontology term record."""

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

from project.graph.ontology.node import OntologyTermNode
from project.relation.derived.meddra_terms.relation import MeddraTerms


terms = MeddraTerms.row_source()


meddra_term_binding = node_binding(
    target=OntologyTermNode,
    rows=terms,
    bind=lambda row: NodeValues(
        build_key=value_expression("OBO:").append(row.term_id),
        properties=OntologyTermNode(
            name=row.term_name,
            parent_id=value_expression(None, logical_type=NullableType(STR)),
        ),
    ),
    name="meddra_term",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The meddra_terms relation fulfils the term use as one term the "
                "vocabulary defines: each row supplies one record, keyed by the "
                "identifier the side-effect rows state, covering every identifier they "
                "use once.",
                limitations=(
                    Limitation(
                        "The record states no parent, because the rows the graph reads "
                        "do not state the vocabulary's hierarchy."
                    ),
                ),
            ),
            claims=(Claim("One term row yields one term record."),),
        ),
    ),
)
