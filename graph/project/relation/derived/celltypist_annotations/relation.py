"""Each marker gene and the cell type it marks, one row per pair."""

from ekatlas import (
    Claim,
    Contract,
    Definition,
    DerivedRelation,
    DerivedRelationOptions,
    FieldDefinition,
    Limitation,
    Meaning,
    Omitted,
    Purpose,
    Selection,
    Shape,
    computed_field,
)

from project.relation.derived.celltypist_annotations._stage import (
    CelltypistMarkerRows,
)


markers = CelltypistMarkerRows.row_source()


class CelltypistKey(Shape):
    cell_type: Selection[str]
    cell_ontology_id: Selection[str]
    marker: Selection[str]


pairs = markers.group_by(
    keys=CelltypistKey,
    by=lambda row: {
        "cell_type": row.cell_type,
        "cell_ontology_id": row.cell_ontology_id,
        "marker": row.marker,
    },
)

pair_key = pairs.shape.by


class CelltypistAnnotations(DerivedRelation(pairs)):
    options = DerivedRelationOptions(
        name="celltypist_annotations",
        contract=Contract(
            definition=Definition(
                grain="one row per cell type and marker gene the atlas states",
                identity=("cell_type", "cell_ontology_id", "marker"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the marker genes the atlas states for each cell type, one row "
                    "per marker, so a consumer can follow a gene to the cell types it "
                    "marks.",
                    limitations=(
                        Limitation(
                            "A marker is the atlas's curated choice for a cell type, not "
                            "a measurement."
                        ),
                        Limitation(
                            "The cell type's ontology identifier is carried but not "
                            "resolved, because the graph does not publish that "
                            "vocabulary."
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "One row is one marker gene and one cell type the atlas states."
                    ),
                ),
            ),
        ),
    )

    cell_type = computed_field(
        pair_key.extract(lambda key: key.cell_type),
        definition=FieldDefinition("The cell type's name."),
        meaning=Omitted,
    )
    cell_ontology_id = computed_field(
        pair_key.extract(lambda key: key.cell_ontology_id),
        definition=FieldDefinition(
            "The cell type's ontology identifier.",
            null_meaning="The row states no ontology identifier.",
        ),
        meaning=Omitted,
    )
    marker = computed_field(
        pair_key.extract(lambda key: key.marker),
        definition=FieldDefinition("The marker gene's symbol."),
        meaning=Omitted,
    )
