"""The cell map's edge rows, as the file states them."""

from ekatlas import (
    Contract, Definition, Field, FieldDefinition, Limitation, Meaning, Omitted,
    Purpose, SourceRelation, SourceRelationOptions, field,
)

from project.asset.ccmap_edges import CcmapEdges


def _text(value: str, absence: str) -> FieldDefinition:
    return FieldDefinition(value, null_meaning=absence)


class CcmapEdgeRows(SourceRelation[CcmapEdges]):
    options = SourceRelationOptions(
        name="ccmap_edge_rows",
        contract=Contract(
            definition=Definition(
                grain="one row per edge the map states",
                identity=("cpath_record_id_a", "interaction_type", "cpath_record_id_b"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the map's edges, one row per edge with the two proteins' "
                    "symbols, the kind of relation and the publication it states.",
                    limitations=(
                        Limitation(
                            "The map writes the two symbols as the edge states them; a "
                            "symbol the map spells in mixed case is carried as written "
                            "here and read in the graph's own case by the relation."
                        ),
                    ),
                ),
            ),
        ),
    )

    cpath_record_id_a: Field[str] = field(
        definition=_text(
            "The map's identifier for the first endpoint.",
            "The row states no first endpoint identifier.",
        ),
        meaning=Omitted,
    )
    interaction_type: Field[str] = field(
        definition=_text(
            "The kind of relation the map states.",
            "The row states no kind.",
        ),
        meaning=Omitted,
    )
    cpath_record_id_b: Field[str] = field(
        definition=_text(
            "The map's identifier for the second endpoint.",
            "The row states no second endpoint identifier.",
        ),
        meaning=Omitted,
    )
    gene_symbol_a: Field[str] = field(
        definition=_text(
            "The first endpoint's symbol as the map writes it.",
            "The row states no first symbol.",
        ),
        meaning=Omitted,
    )
    gene_symbol_b: Field[str] = field(
        definition=_text(
            "The second endpoint's symbol as the map writes it.",
            "The row states no second symbol.",
        ),
        meaning=Omitted,
    )
    interaction_data_source: Field[str] = field(
        definition=_text(
            "The source the map credits the edge to.",
            "The row states no source.",
        ),
        meaning=Omitted,
    )
    interaction_pubmed_id: Field[str] = field(
        definition=_text(
            "The publication the map cites for the edge.",
            "The row cites no publication.",
        ),
        meaning=Omitted,
    )
