"""Bind the Reactome membership rows to the pathway record."""

from ekatlas import (
    BindingOptions,
    Claim,
    Limitation,
    Meaning,
    NodeValues,
    Purpose,
    node_binding,
)

from project.graph.pathway.node import PathwayNode
from project.relation.derived.reactome_members.relation import ReactomeMembers


members = ReactomeMembers.row_source()


reactome_pathway_binding = node_binding(
    target=PathwayNode,
    rows=members,
    bind=lambda row: NodeValues(
        build_key=row.pathway_key,
        properties=PathwayNode(name=row.pathway_name),
    ),
    name="reactome_pathway",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The reactome_members relation fulfils the pathway use as one pathway "
                "the database lists: each member row supplies the pathway it belongs "
                "to, keyed by the database's own identifier, covering every pathway "
                "the mapping places a protein in, once each.",
                limitations=(
                    Limitation(
                        "The key is the Reactome identifier the file writes, and the "
                        "name is the one the same row states."
                    ),
                ),
            ),
            claims=(Claim("One member row names one pathway."),),
        ),
    ),
)
