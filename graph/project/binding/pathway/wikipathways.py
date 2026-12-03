"""Bind the pathway membership rows to the pathway record."""

from ekatlas import (
    BindingOptions, Claim, Limitation, Meaning, NodeValues, Purpose,
    node_binding, value_expression,
)

from project.graph.pathway.node import PathwayNode
from project.relation.source.wikipathways.members import WikipathwaysMembers


rows = WikipathwaysMembers.row_source()


wikipathways_pathway_binding = node_binding(
    target=PathwayNode,
    rows=rows,
    bind=lambda row: NodeValues(
        build_key=value_expression("WIKIPATHWAYS:").append(
            row.pathway.alter_rows().drop_null()
        ),
        properties=PathwayNode(name=row.pathway_name),
    ),
    name="wikipathways_pathway",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The wikipathways_members relation fulfils the pathway use as one "
                "pathway the resource states: each row supplies one record, keyed by "
                "the pathway's identifier, covering every pathway the documents name "
                "once.",
                limitations=(
                    Limitation(
                        "A pathway whose document states no title supplies a record "
                        "with an absent name."
                    ),
                ),
            ),
            claims=(Claim("One pathway row yields one pathway record."),),
        ),
    ),
)
