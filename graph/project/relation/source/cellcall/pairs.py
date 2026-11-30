"""The ligand-receptor rows, as the resource states them."""

from ekatlas import (
    Contract, Definition, Field, FieldDefinition, Limitation, Meaning, Omitted,
    Purpose, SourceRelation, SourceRelationOptions, field,
)

from project.asset.cellcall import Cellcall


def _text(value: str, absence: str) -> FieldDefinition:
    return FieldDefinition(value, null_meaning=absence)


class CellcallPairs(SourceRelation[Cellcall]):
    options = SourceRelationOptions(
        name="cellcall_pairs",
        contract=Contract(
            definition=Definition(
                grain="one row per ligand, receptor and factor",
                identity=("ligand_id", "receptor_id", "tf_id", "pathway_id"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the ligand-receptor pairs the resource states, one row per "
                    "ligand, receptor and factor.",
                    limitations=(
                        Limitation("A row states a pair and a factor; the graph reads the pair."),
                    ),
                ),
            ),
        ),
    )

    ligand_id: Field[str] = field(
        definition=_text("The ligand's identifier.", "The row states no ligand identifier."),
        meaning=Omitted,
    )
    receptor_id: Field[str] = field(
        definition=_text("The receptor's identifier.", "The row states no receptor identifier."),
        meaning=Omitted,
    )
    tf_id: Field[str] = field(
        definition=_text("The factor's identifier.", "The row states no factor identifier."),
        meaning=Omitted,
    )
    pathway_id: Field[str] = field(
        definition=_text("The pathway's identifier.", "The row states no pathway identifier."),
        meaning=Omitted,
    )
    ligand_symbol: Field[str] = field(
        definition=_text("The ligand's gene symbol.", "The row states no ligand."),
        meaning=Omitted,
    )
    receptor_symbol: Field[str] = field(
        definition=_text("The receptor's gene symbol.", "The row states no receptor."),
        meaning=Omitted,
    )
