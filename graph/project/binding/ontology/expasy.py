"""Bind the enzyme commission records to the ontology term record."""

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
from project.relation.source.expasy.enzymes import ExpasyEnzymes


enzymes = ExpasyEnzymes.row_source()


expasy_term_binding = node_binding(
    target=OntologyTermNode,
    rows=enzymes,
    bind=lambda row: NodeValues(
        build_key=value_expression("OBO:EC:").append(
            row.id.alter_rows().drop_null()
        ),
        properties=OntologyTermNode(
            name=row.de,
            parent_id=value_expression(None, logical_type=NullableType(STR)),
            generic_slim=value_expression(None, logical_type=NullableType(BOOL)),
        ),
    ),
    name="expasy_term",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The expasy_enzymes relation fulfils the term use as one enzyme "
                "commission number the database defines: each record supplies one "
                "record, keyed by the number, covering every number the file states "
                "once.",
                limitations=(
                    Limitation(
                        "The record states no parent; the graph carries no parent for a "
                        "commission number rather than inventing a hierarchy."
                    ),
                ),
            ),
            claims=(Claim("One enzyme record yields one term record."),),
        ),
    ),
)
