"""Bind the gene-set membership rows to the pathway record."""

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
from project.relation.derived.msigdb_members.relation import MsigdbMembers


members = MsigdbMembers.row_source()


msigdb_pathway_binding = node_binding(
    target=PathwayNode,
    rows=members,
    bind=lambda row: NodeValues(
        build_key=row.pathway_key,
        properties=PathwayNode(name=row.pathway_name),
    ),
    name="msigdb_pathway",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The msigdb_members relation fulfils the pathway use as one gene set the "
                "file lists: each member row supplies the set it belongs to, keyed by "
                "the set's own identifier, covering every set the file lists, once "
                "each.",
                limitations=(
                    Limitation(
                        "The key is the set identifier the file writes, and the name is "
                        "that identifier, because the file's second column is the set's "
                        "web page rather than a name."
                    ),
                ),
            ),
            claims=(Claim("One member row names one gene set."),),
        ),
    ),
)
