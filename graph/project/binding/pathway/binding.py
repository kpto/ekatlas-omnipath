"""Bind the membership rows to the pathway record."""

from ekatlas import (
    BindingOptions,
    Claim,
    Limitation,
    Meaning,
    NodeValues,
    Purpose,
    node_binding,
    value_expression,
)

from project.graph.pathway.node import PathwayNode
from project.relation.source.netpath.membership import NetpathMembership


membership = NetpathMembership.row_source()


pathway_binding = node_binding(
    target=PathwayNode,
    rows=membership,
    bind=lambda row: NodeValues(
        build_key=value_expression("NETPATH:").append(
            row.pathway.alter_rows().drop_null()
        ),
        properties=PathwayNode(name=row.pathway),
    ),
    name="netpath_pathway",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The membership relation fulfils the pathway use as one pathway the "
                "source states: each row supplies the pathway it names, keyed by that "
                "name because the source states no identifier, covering every pathway "
                "the source lists, once each.",
                limitations=(
                    Limitation(
                        "The key is the source's name for the pathway, so a rename or "
                        "two pathways a source spells the same is one record."
                    ),
                ),
            ),
            claims=(Claim("One membership row names one pathway."),),
        ),
    ),
)
