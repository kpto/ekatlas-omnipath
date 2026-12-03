"""Bind the pathway-figure membership rows to the pathway record."""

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
from project.relation.derived.pfocr_members.relation import PfocrMembers


members = PfocrMembers.row_source()


pfocr_pathway_binding = node_binding(
    target=PathwayNode,
    rows=members,
    bind=lambda row: NodeValues(
        build_key=row.pathway_key,
        properties=PathwayNode(name=row.pathway_name),
    ),
    name="pfocr_pathway",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The pfocr_members relation fulfils the pathway use as one figure the "
                "file lists: each member row supplies the figure it belongs to, keyed "
                "by the figure's own identifier, covering every figure the file lists, "
                "once each.",
                limitations=(
                    Limitation(
                        "The key is the figure identifier the file writes, and the name "
                        "is the description the file states; the name is the pathway "
                        "the figure depicts, not the figure's own title."
                    ),
                ),
            ),
            claims=(Claim("One member row names one pathway figure."),),
        ),
    ),
)
