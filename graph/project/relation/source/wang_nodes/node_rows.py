"""The network's node rows, as the file states them."""

from ekatlas import (
    Contract, Definition, Field, FieldDefinition, Limitation, Meaning, Omitted,
    Purpose, SourceRelation, SourceRelationOptions, field,
)

from project.asset.wang_nodes import WangNodes


def _text(value: str, absence: str) -> FieldDefinition:
    return FieldDefinition(value, null_meaning=absence)


class WangNodeRows(SourceRelation[WangNodes]):
    options = SourceRelationOptions(
        name="wang_node_rows",
        contract=Contract(
            definition=Definition(
                grain="one row per node the network states",
                identity=("node_number_in_the_network",),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the network's nodes, one row per node with the number it "
                    "gives, the gene name it states and its Entrez identifier.",
                    limitations=(
                        Limitation(
                            "The node number is local to the network; the graph reads "
                            "it to resolve the network's links."
                        ),
                    ),
                ),
            ),
        ),
    )

    node_number_in_the_network: Field[str] = field(
        definition=_text(
            "The number the network gives the node.",
            "The row states no node number.",
        ),
        meaning=Omitted,
    )
    gene_name: Field[str] = field(
        definition=_text(
            "The gene name the network states for the node.",
            "The row states no gene name.",
        ),
        meaning=Omitted,
    )
    entrez_gene_id: Field[str] = field(
        definition=_text(
            "The Entrez identifier the network states for the node.",
            "The row states no Entrez identifier.",
        ),
        meaning=Omitted,
    )
    molecular_function: Field[str] = field(
        definition=_text(
            "The molecular function the network assigns the node.",
            "The row states no function.",
        ),
        meaning=Omitted,
    )
    cellular_location: Field[str] = field(
        definition=_text(
            "The cellular location the network assigns the node.",
            "The row states no location.",
        ),
        meaning=Omitted,
    )
