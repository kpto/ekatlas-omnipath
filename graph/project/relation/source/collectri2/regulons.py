"""The merged regulome rows, as the file states them."""

from ekatlas import (
    Contract, Definition, Field, FieldDefinition, Limitation, Meaning, Omitted,
    Purpose, SourceRelation, SourceRelationOptions, field,
)

from project.asset.collectri2 import CollecTri2


def _text(value: str, absence: str) -> FieldDefinition:
    return FieldDefinition(value, null_meaning=absence)


class CollecTri2Rows(SourceRelation[CollecTri2]):
    options = SourceRelationOptions(
        name="collectri2_rows",
        contract=Contract(
            definition=Definition(
                grain="one row per factor and target the merged resource states",
                identity=("source", "target"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the merged regulome rows the resource states, one row per "
                    "factor and target, with the sign and the factor's category.",
                    limitations=(
                        Limitation(
                            "A row is the resource's own merge; it names no set and no "
                            "publication behind the pair."
                        ),
                    ),
                ),
            ),
        ),
    )

    source: Field[str] = field(
        definition=_text(
            "The transcription factor's gene symbol.",
            "The row states no factor.",
        ),
        meaning=Omitted,
    )
    target: Field[str] = field(
        definition=_text(
            "The target gene's symbol.",
            "The row states no target.",
        ),
        meaning=Omitted,
    )
    weight: Field[str] = field(
        definition=_text(
            "The signed number the resource states for the pair's regulation.",
            "The row states no sign.",
        ),
        meaning=Omitted,
    )
    tf_type: Field[str] = field(
        definition=_text(
            "The factor's category as the resource states it.",
            "The row states no category.",
        ),
        meaning=Omitted,
    )
