"""The expression rows, as the atlas states them."""

from ekatlas import (
    Contract, Definition, Field, FieldDefinition, Limitation, Meaning, Omitted,
    Purpose, SourceRelation, SourceRelationOptions, field,
)

from project.asset.proteinatlas import ProteinAtlas


def _text(value, absence):
    return FieldDefinition(value, null_meaning=absence)


class ProteinAtlasExpression(SourceRelation[ProteinAtlas]):
    options = SourceRelationOptions(
        name="expression",
        contract=Contract(
            definition=Definition(
                grain="one row per gene, tissue and cell type",
                identity=("gene", "tissue", "cell_type"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the atlas's expression rows, one row per gene, tissue and cell type.",
                    limitations=(
                        Limitation("A row states the atlas's own observation, not a measurement of abundance."),
                    ),
                ),
            ),
        ),
    )

    gene: Field[str] = field(
        definition=_text("The gene's symbol as the atlas writes it.", "The atlas states no gene."),
        meaning=Omitted,
    )
    tissue: Field[str] = field(
        definition=_text("The tissue the atlas names.", "The atlas names no tissue."),
        meaning=Omitted,
    )
    cell_type: Field[str] = field(
        definition=_text("The cell type the atlas names.", "The atlas names no cell type."),
        meaning=Omitted,
    )
