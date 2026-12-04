"""Bind the domain vocabulary to the ontology term record."""

from ekatlas import (
    STR, BindingOptions, Claim, Limitation, Meaning, NodeValues, NullableType,
    Purpose, node_binding, value_expression,
    BOOL,
)

from project.graph.ontology.node import OntologyTermNode
from project.relation.derived.pfam_terms.relation import PfamTerms


terms = PfamTerms.row_source()


pfam_term_binding = node_binding(
    target=OntologyTermNode,
    rows=terms,
    bind=lambda row: NodeValues(
        build_key=value_expression("OBO:").append(row.term_id),
        properties=OntologyTermNode(
            name=row.term_name,
            parent_id=value_expression(None, logical_type=NullableType(STR)),
            generic_slim=value_expression(None, logical_type=NullableType(BOOL)),
        ),
    ),
    name="pfam_term",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The pfam_terms relation fulfils the term use as one domain the mapping "
                "rows name: each row supplies one record, keyed by the accession.",
                limitations=(Limitation("The record states no parent, because the rows state none."),),
            ),
            claims=(Claim("One term row yields one term record."),),
        ),
    ),
)
