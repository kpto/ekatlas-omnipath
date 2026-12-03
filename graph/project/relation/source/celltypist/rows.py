"""The cell-type rows, as the workbook states them."""

from ekatlas import (
    Contract, Definition, Field, FieldDefinition, Limitation, Meaning, Omitted,
    Purpose, SourceRelation, SourceRelationOptions, field,
)

from project.asset.celltypist import Celltypist


def _text(value: str, absence: str) -> FieldDefinition:
    return FieldDefinition(value, null_meaning=absence)


class CelltypistRows(SourceRelation[Celltypist]):
    options = SourceRelationOptions(
        name="celltypist_rows",
        contract=Contract(
            definition=Definition(
                grain="one row per cell type the workbook states",
                identity=("low_hierarchy_cell_types", "cell_ontology_id"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the cell types the workbook states, one row per cell type with "
                    "its name, its ontology identifier and its curated marker genes.",
                    limitations=(
                        Limitation(
                            "A cell type's markers are one text value in the workbook's "
                            "order; the graph expands it in a relation, not here."
                        ),
                    ),
                ),
            ),
        ),
    )

    low_hierarchy_cell_types: Field[str] = field(
        definition=_text(
            "The cell type's name at the lower hierarchy.",
            "The row states no cell type name.",
        ),
        meaning=Omitted,
    )
    cell_ontology_id: Field[str] = field(
        definition=_text(
            "The cell type's ontology identifier.",
            "The row states no ontology identifier.",
        ),
        meaning=Omitted,
    )
    curated_markers: Field[str] = field(
        definition=_text(
            "The cell type's curated markers, one comma-separated symbol per gene.",
            "The row lists no marker.",
        ),
        meaning=Omitted,
    )
