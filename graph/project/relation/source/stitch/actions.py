"""The action rows, as the file states them."""

from ekatlas import (
    Contract, Definition, Field, FieldDefinition, Limitation, Meaning, Omitted,
    Purpose, SourceRelation, SourceRelationOptions, field,
)

from project.asset.stitch import Stitch


def _text(value: str, absence: str) -> FieldDefinition:
    return FieldDefinition(value, null_meaning=absence)


class StitchActions(SourceRelation[Stitch]):
    options = SourceRelationOptions(
        name="stitch_actions",
        contract=Contract(
            definition=Definition(
                grain="one row per protein and chemical action the file states",
                identity=("item_id_a", "item_id_b", "mode"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the protein and chemical actions the file states, one row "
                    "per pair with the action's mode and confidence.",
                    limitations=(
                        Limitation(
                            "The file states each pair in both orders and in several "
                            "modes; the graph reads the human binding rows with the "
                            "protein stated first."
                        ),
                    ),
                ),
            ),
        ),
    )

    protein_id: Field[str] = field(
        name="item_id_a",
        definition=_text(
            "The protein's identifier, in the resource's own system.",
            "The row states no protein.",
        ),
        meaning=Omitted,
    )
    chemical_id: Field[str] = field(
        name="item_id_b",
        definition=_text(
            "The chemical's identifier, in the resource's own system.",
            "The row states no chemical.",
        ),
        meaning=Omitted,
    )
    mode: Field[str] = field(
        definition=_text(
            "The mode of the recorded action.",
            "The row states no mode.",
        ),
        meaning=Omitted,
    )
    score: Field[str] = field(
        definition=_text(
            "The confidence the resource states.",
            "The row states no confidence.",
        ),
        meaning=Omitted,
    )
