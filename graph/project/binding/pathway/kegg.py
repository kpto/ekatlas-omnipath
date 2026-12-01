"""Bind the KEGG membership rows to the pathway record."""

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
from project.relation.derived.kegg_members.relation import KeggMembers


members = KeggMembers.row_source()


kegg_pathway_binding = node_binding(
    target=PathwayNode,
    rows=members,
    bind=lambda row: NodeValues(
        build_key=row.pathway_key,
        properties=PathwayNode(name=row.pathway_name),
    ),
    name="kegg_pathway",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The kegg_members relation fulfils the pathway use as one pathway the "
                "file lists: each member row supplies the pathway it belongs to, "
                "keyed by the pathway's own identifier, covering every pathway the "
                "file lists, once each.",
                limitations=(
                    Limitation(
                        "The key is the KEGG identifier the file writes, and the name "
                        "is the one embedded in the file's description; a rename is one "
                        "record."
                    ),
                ),
            ),
            claims=(Claim("One member row names one pathway."),),
        ),
    ),
)
