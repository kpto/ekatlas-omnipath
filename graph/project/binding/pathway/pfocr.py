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
from project.relation.derived.pfocr_pathways.relation import PfocrPathways


members = PfocrPathways.row_source()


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
                "The pfocr_pathways relation fulfils the pathway use as one figure "
                "either file lists: each member row supplies the figure it belongs to, "
                "keyed by the figure's own identifier, covering every figure that lists "
                "a gene or a chemical, once each.",
                limitations=(
                    Limitation(
                        "A figure the two files name differently is one record; the "
                        "graph keeps one of the names."
                    ),
                ),
            ),
            claims=(Claim("One member row names one pathway figure."),),
        ),
    ),
)
