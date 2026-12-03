"""Expand each cell type's marker list into one row per marker.

The atlas states a cell type's markers as a list in one cell, so the step here
splits the list and expands it, carrying the cell type onto each marker.
"""

from ekatlas import (
    Definition,
    Omitted,
    Stage,
    StageOptions,
    computed_field,
    value_expression,
)

from project.expression.split_text import split_text
from project.relation.source.celltypist.rows import CelltypistRows


rows = CelltypistRows.row_source()


class CelltypistMarkerRows(Stage(rows)):
    options = StageOptions(
        name="celltypist_marker_rows",
        definition=Definition(
            grain="one row per cell type and listed marker",
            identity=("cell_type", "cell_ontology_id", "marker"),
        ),
    )

    cell_type = computed_field(
        rows.shape.low_hierarchy_cell_types.alter_rows().drop_null(),
        meaning=Omitted,
    )
    cell_ontology_id = computed_field(
        rows.shape.cell_ontology_id.alter_rows().drop_null(), meaning=Omitted
    )
    marker = computed_field(
        split_text(
            rows.shape.curated_markers.alter_rows().drop_null(),
            value_expression(", "),
        )
        .alter_rows()
        .expand(),
        meaning=Omitted,
    )
