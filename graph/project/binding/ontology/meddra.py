"""Bind the vocabulary's terms to the ontology term record."""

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
    BOOL,
)

from project.graph.ontology.node import OntologyTermNode
from project.relation.source.sider_meddra.terms import MeddraTerms


terms = MeddraTerms.row_source()


meddra_term_binding = node_binding(
    target=OntologyTermNode,
    rows=terms,
    bind=lambda row: NodeValues(
        build_key=value_expression("OBO:").append(
            row.concept_id.alter_rows().drop_null()
        ),
        properties=OntologyTermNode(
            name=row.term_name,
            parent_id=value_expression(None, logical_type=NullableType(STR)),
            generic_slim=value_expression(None, logical_type=NullableType(BOOL)),
        ),
    ),
    name="meddra_term",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The meddra_terms relation fulfils the term use as one term the "
                "vocabulary defines: each row supplies one record, keyed by the "
                "concept identifier, covering every preferred term the file states "
                "once.",
                limitations=(
                    Limitation(
                        "The record states no parent, because the file the graph reads "
                        "does not state the vocabulary's hierarchy."
                    ),
                ),
            ),
            claims=(Claim("One term row yields one term record."),),
        ),
    ),
)
