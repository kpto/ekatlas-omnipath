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

from project.asset.lrdb import Lrdb


def _text(value: str, absence: str) -> FieldDefinition:
    return FieldDefinition(value, null_meaning=absence)


class LrdbPairs(SourceRelation[Lrdb]):
    options = SourceRelationOptions(
        name="lrdb_pairs",
        contract=Contract(
            definition=Definition(
                grain="one row per ligand and receptor",
                identity=("ligand", "receptor"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the ligand-receptor pairs the resource states, one row per "
                    "ligand and receptor.",
                    limitations=(
                        Limitation(
                            "A row is the resource's own pairing; it states no cell "
                            "type, tissue or effect."
                        ),
                    ),
                ),
            ),
        ),
    )

    ligand: Field[str] = field(
        definition=_text(
            "The ligand's gene symbol.",
            "The row states no ligand.",
        ),
        meaning=Omitted,
    )
    receptor: Field[str] = field(
        definition=_text(
            "The receptor's gene symbol.",
            "The row states no receptor.",
        ),
        meaning=Omitted,
    )
    ligand_name: Field[str] = field(
        definition=_text(
            "The ligand's protein name.",
            "The row states no ligand name.",
        ),
        meaning=Omitted,
    )
    receptor_name: Field[str] = field(
        definition=_text(
            "The receptor's protein name.",
            "The row states no receptor name.",
        ),
        meaning=Omitted,
    )
