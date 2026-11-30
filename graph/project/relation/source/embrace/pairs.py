"""The ligand-receptor rows, as the workbook states them."""

from ekatlas import (
    Contract,
    Definition,
    Field,
    FieldDefinition,
    Limitation,
    Meaning,
    Omitted,
    Purpose,
    SourceRelation,
    SourceRelationOptions,
    field,
)

from project.asset.embrace import Embrace


class EmbracePairs(SourceRelation[Embrace]):
    options = SourceRelationOptions(
        name="ligand_receptor_pairs",
        contract=Contract(
            definition=Definition(
                grain="one row per ligand and receptor the workbook states",
                identity=("ligand_symbol", "receptor_symbol"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the ligand-receptor pairs the workbook states, one row per "
                    "ligand and receptor.",
                    limitations=(
                        Limitation(
                            "A row is the resource's own pairing; it states no "
                            "direction, no effect and no cell type."
                        ),
                    ),
                ),
            ),
        ),
    )

    ligand_symbol: Field[str] = field(
        definition=FieldDefinition(
            "The ligand's gene symbol as the workbook writes it.",
            null_meaning="The workbook states no ligand.",
        ),
        meaning=Omitted,
    )
    receptor_symbol: Field[str] = field(
        definition=FieldDefinition(
            "The receptor's gene symbol as the workbook writes it.",
            null_meaning="The workbook states no receptor.",
        ),
        meaning=Omitted,
    )
