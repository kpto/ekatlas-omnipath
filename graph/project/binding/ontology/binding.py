"""Bind the vocabulary's terms to the ontology term record."""

from ekatlas import (
    BindingOptions,
    Claim,
    Limitation,
    Meaning,
    NodeValues,
    Purpose,
    node_binding,
    value_expression,
    BOOL, NullableType,
)

from project.graph.ontology.node import OntologyTermNode
from project.relation.source.psi_mi.terms import PsiMiTerms


terms = PsiMiTerms.row_source()


term_binding = node_binding(
    target=OntologyTermNode,
    rows=terms,
    bind=lambda row: NodeValues(
        build_key=value_expression("OBO:").append(
            row.term_id.alter_rows().drop_null()
        ),
        properties=OntologyTermNode(
            name=row.term_name,
            parent_id=row.parent_id,
            generic_slim=value_expression(None, logical_type=NullableType(BOOL)),
        ),
    ),
    name="psi_mi_term",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The terms relation fulfils the term use as one term the vocabulary "
                "defines: each row supplies one record, keyed by the identifier, "
                "covering every term the file states once.",
                limitations=(
                    Limitation(
                        "A term with no name still supplies a record; the name is "
                        "absent rather than invented."
                    ),
                ),
            ),
            claims=(Claim("One term row yields one term record."),),
        ),
    ),
)
