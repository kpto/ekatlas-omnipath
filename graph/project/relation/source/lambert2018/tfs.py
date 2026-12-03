"""The assessed-gene rows, as the workbook states them."""

from ekatlas import (
    Contract, Definition, Field, FieldDefinition, Limitation, Meaning, Omitted,
    Purpose, SourceRelation, SourceRelationOptions, field,
)

from project.asset.lambert2018 import Lambert2018


def _text(value: str, absence: str) -> FieldDefinition:
    return FieldDefinition(value, null_meaning=absence)


class LambertTfRows(SourceRelation[Lambert2018]):
    options = SourceRelationOptions(
        name="lambert_tf_rows",
        contract=Contract(
            definition=Definition(
                grain="one row per gene the census assesses",
                identity=("id",),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the genes the census assesses, one row per gene with its "
                    "identifier, its symbol, its DNA-binding domain and the census's "
                    "assessment.",
                    limitations=(
                        Limitation(
                            "The sheet states a group header above the field header; the "
                            "declared skip names the field header."
                        ),
                    ),
                ),
            ),
        ),
    )

    id: Field[str] = field(
        definition=_text(
            "The gene's identifier.",
            "The row states no identifier.",
        ),
        meaning=Omitted,
    )
    name: Field[str] = field(
        definition=_text(
            "The gene's symbol.",
            "The row states no symbol.",
        ),
        meaning=Omitted,
    )
    dbd: Field[str] = field(
        definition=_text(
            "The DNA-binding domain the census states.",
            "The row states no domain.",
        ),
        meaning=Omitted,
    )
    tf_assessment: Field[str] = field(
        definition=_text(
            "The census's assessment of the gene.",
            "The row states no assessment.",
        ),
        meaning=Omitted,
    )
