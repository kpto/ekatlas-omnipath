"""The microRNA-target rows, as the file states them."""

from ekatlas import (
    Contract, Definition, Field, FieldDefinition, Limitation, Meaning, Omitted,
    Purpose, SourceRelation, SourceRelationOptions, field,
)

from project.asset.mir2dis import Mir2Dis


def _text(value: str, absence: str) -> FieldDefinition:
    return FieldDefinition(value, null_meaning=absence)


class Mir2DisTargets(SourceRelation[Mir2Dis]):
    options = SourceRelationOptions(
        name="mir2dis_rows",
        contract=Contract(
            definition=Definition(
                grain="one row per microRNA, target and reference",
                identity=("mirna", "validated_target", "reference"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the pairs the resource curated, one row per microRNA, target "
                    "and reference.",
                    limitations=(
                        Limitation(
                            "A row is a curated reading of a publication and states no "
                            "effect."
                        ),
                    ),
                ),
            ),
        ),
    )

    mirna: Field[str] = field(
        name="mirna",
        definition=_text(
            "The microRNA's name as the resource writes it.",
            "The row states no microRNA.",
        ),
        meaning=Omitted,
    )
    validated_target: Field[str] = field(
        name="validated_target",
        definition=_text(
            "The validated target as the resource writes it.",
            "The row states no target.",
        ),
        meaning=Omitted,
    )
    reference: Field[str] = field(
        definition=_text(
            "The reference title the resource states.",
            "The row states no reference.",
        ),
        meaning=Omitted,
    )
