"""Bind the superseded identifiers to the ontology term record."""

from ekatlas import (
    BOOL,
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
from project.relation.source.elm_depr.renames import ElmRenames


rows = ElmRenames.row_source()


elm_superseded_term_binding = node_binding(
    target=OntologyTermNode,
    rows=rows,
    bind=lambda row: NodeValues(
        build_key=value_expression("OBO:").append(
            row.renamed_from.alter_rows().drop_null()
        ),
        properties=OntologyTermNode(
            name=value_expression(None, logical_type=NullableType(STR)),
            parent_id=value_expression(None, logical_type=NullableType(STR)),
            generic_slim=value_expression(None, logical_type=NullableType(BOOL)),
        ),
    ),
    name="elm_superseded_term",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The elm_renames relation fulfils the term use as one identifier the "
                "resource states it has superseded: each row supplies one record, keyed "
                "by the old identifier, so an old identifier a consumer holds names a "
                "term it can reach the current one from.",
                limitations=(
                    Limitation(
                        "The record states no name and no parent, because the rename "
                        "list states neither; the identifier is all the resource states."
                    ),
                ),
            ),
            claims=(Claim("One rename row yields one superseded term record."),),
        ),
    ),
)
