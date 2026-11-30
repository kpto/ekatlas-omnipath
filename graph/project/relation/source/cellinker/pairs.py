"""The ligand-receptor rows, as the resource states them."""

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

from project.asset.cellinker import Cellinker


def _text(value: str, absence: str) -> FieldDefinition:
    return FieldDefinition(value, null_meaning=absence)


class CellinkerPairs(SourceRelation[Cellinker]):
    options = SourceRelationOptions(
        name="cellinker_pairs",
        contract=Contract(
            definition=Definition(
                grain="one row per ligand and receptor",
                identity=("ligand_id", "receptor_id", "lrid"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the ligand-receptor pairs the resource states, one row per "
                    "ligand and receptor, with the location it records for the ligand.",
                    limitations=(
                        Limitation(
                            "A row is the resource's own pairing; it states no cell "
                            "type and no effect."
                        ),
                    ),
                ),
            ),
        ),
    )

    ligand_id: Field[str] = field(
        definition=_text(
            "The ligand's identifier.",
            "The row states no ligand identifier.",
        ),
        meaning=Omitted,
    )
    ligand_symbol: Field[str] = field(
        definition=_text(
            "The ligand's gene symbol.",
            "The row states no ligand.",
        ),
        meaning=Omitted,
    )
    ligand_location: Field[str] = field(
        definition=_text(
            "The location the row records for the ligand.",
            "The row records no location for the ligand.",
        ),
        meaning=Omitted,
    )
    receptor_id: Field[str] = field(
        definition=_text(
            "The receptor's identifier.",
            "The row states no receptor identifier.",
        ),
        meaning=Omitted,
    )
    receptor_symbol: Field[str] = field(
        definition=_text(
            "The receptor's gene symbol.",
            "The row states no receptor.",
        ),
        meaning=Omitted,
    )
    lrid: Field[str] = field(
        definition=_text(
            "The resource's own identifier for the pair.",
            "The row states no pair identifier.",
        ),
        meaning=Omitted,
    )
