"""Resolve each link's two node numbers onto the gene names the network states.

The network writes a link as two node numbers and keeps the molecules in a
separate node table, so the steps here join each link's two numbers against the
node table and only then name the molecules the link joins.
"""

from ekatlas import (
    Definition,
    Omitted,
    Stage,
    StageOptions,
    computed_field,
    value_expression,
)

from project.relation.source.wang_edges.edge_rows import WangEdgeRows
from project.relation.source.wang_nodes.node_rows import WangNodeRows


edges = WangEdgeRows.row_source()
nodes = WangNodeRows.row_source()


first_join = edges.join(
    nodes,
    on=lambda edge, node: (edge.from_node_number, node.node_number_in_the_network),
    how="inner",
)


class WangFirstRows(Stage(first_join)):
    options = StageOptions(
        name="wang_first_rows",
        definition=Definition(
            grain="one row per link, naming the molecule it runs from",
            identity=("link_key",),
        ),
    )

    link_key = computed_field(
        first_join.shape.left.extract(lambda row: row.from_node_number)
        .alter_rows()
        .drop_null()
        .append("::")
        .append(
            first_join.shape.left.extract(lambda row: row.to_node_number)
            .alter_rows()
            .drop_null()
        )
        .append("::")
        .append(
            first_join.shape.left.extract(lambda row: row.link_type)
            .alter_rows()
            .drop_null()
        ),
        meaning=Omitted,
    )
    left_symbol = computed_field(
        value_expression("HGNC:").append(
            first_join.shape.right.extract(lambda row: row.gene_name)
            .alter_rows()
            .drop_null()
        ),
        meaning=Omitted,
    )
    to_node_number = computed_field(
        first_join.shape.left.extract(lambda row: row.to_node_number),
        meaning=Omitted,
    )
    link_type = computed_field(
        first_join.shape.left.extract(lambda row: row.link_type),
        meaning=Omitted,
    )


second_join = WangFirstRows.row_source().join(
    nodes,
    on=lambda row, node: (row.to_node_number, node.node_number_in_the_network),
    how="inner",
)


class WangSecondRows(Stage(second_join)):
    options = StageOptions(
        name="wang_second_rows",
        definition=Definition(
            grain="one row per link, naming both molecules it joins",
            identity=("link_key",),
        ),
    )

    link_key = computed_field(
        second_join.shape.left.extract(lambda row: row.link_key),
        meaning=Omitted,
    )
    left_symbol = computed_field(
        second_join.shape.left.extract(lambda row: row.left_symbol),
        meaning=Omitted,
    )
    right_symbol = computed_field(
        value_expression("HGNC:").append(
            second_join.shape.right.extract(lambda row: row.gene_name)
            .alter_rows()
            .drop_null()
        ),
        meaning=Omitted,
    )
    link_type = computed_field(
        second_join.shape.left.extract(lambda row: row.link_type),
        meaning=Omitted,
    )
