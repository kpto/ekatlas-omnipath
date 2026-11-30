"""The ligand-receptor rows, as the resource states them."""

from ekatlas import (
    Contract, Definition, Field, FieldDefinition, Limitation, Meaning, Omitted,
    Purpose, SourceRelation, SourceRelationOptions, field,
)

from project.asset.connectomedb2025 import ConnectomeDb2025


def _text(value: str, absence: str) -> FieldDefinition:
    return FieldDefinition(value, null_meaning=absence)


class ConnectomeDb2025Pairs(SourceRelation[ConnectomeDb2025]):
    options = SourceRelationOptions(
        name="connectomedb2025_pairs",
        contract=Contract(
            definition=Definition(
                grain="one row per ligand and receptor",
                identity=("interaction_id",),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the ligand-receptor pairs the resource states, one row per pair.",
                    limitations=(
                        Limitation("A row is the resource's own pairing; it states no cell type or effect."),
                    ),
                ),
            ),
        ),
    )

    interaction_id: Field[str] = field(
        definition=_text("The resource's identifier for the pair.", "The row states no identifier."),
        meaning=Omitted,
    )
    ligand_symbols: Field[str] = field(
        definition=_text("The ligand's symbol or symbols.", "The row states no ligand."),
        meaning=Omitted,
    )
    receptor_symbols: Field[str] = field(
        definition=_text("The receptor's symbol or symbols.", "The row states no receptor."),
        meaning=Omitted,
    )
