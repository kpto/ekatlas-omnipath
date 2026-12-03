"""The network's link rows, as the file states them."""

from ekatlas import (
    Contract, Definition, Field, FieldDefinition, Limitation, Meaning, Omitted,
    Purpose, SourceRelation, SourceRelationOptions, field,
)

from project.asset.wang_edges import WangEdges


def _text(value: str, absence: str) -> FieldDefinition:
    return FieldDefinition(value, null_meaning=absence)


class WangEdgeRows(SourceRelation[WangEdges]):
    options = SourceRelationOptions(
        name="wang_edge_rows",
        contract=Contract(
            definition=Definition(
                grain="one row per link the network states",
                identity=("from_node_number", "to_node_number", "link_type"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the network's links, one row per link with the two node "
                    "numbers it joins and the sign it states.",
                    limitations=(
                        Limitation(
                            "A link names two node numbers, not two molecules; the "
                            "graph resolves each against the network's node table."
                        ),
                    ),
                ),
            ),
        ),
    )

    from_node_number: Field[str] = field(
        definition=_text(
            "The number of the node the link runs from.",
            "The row states no origin node.",
        ),
        meaning=Omitted,
    )
    to_node_number: Field[str] = field(
        definition=_text(
            "The number of the node the link runs to.",
            "The row states no target node.",
        ),
        meaning=Omitted,
    )
    link_type: Field[str] = field(
        definition=_text(
            "The sign the network states for the link.",
            "The row states no sign.",
        ),
        meaning=Omitted,
    )
