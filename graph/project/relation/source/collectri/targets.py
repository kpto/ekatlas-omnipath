"""The CollecTRI target rows, as the file states them."""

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

from project.asset.collectri import CollecTri


def _text(value: str, absence: str) -> FieldDefinition:
    return FieldDefinition(value, null_meaning=absence)


class CollecTriTargets(SourceRelation[CollecTri]):
    options = SourceRelationOptions(
        name="targets",
        contract=Contract(
            definition=Definition(
                grain="one row per transcription factor and target gene the source states",
                identity=("source", "target"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the regulations the combined resource states, one row per "
                    "transcription factor and target gene.",
                    limitations=(
                        Limitation(
                            "A row is the combined resource's own reading of the sets "
                            "it merged; it is not one independent observation."
                        ),
                    ),
                ),
            ),
        ),
    )

    source: Field[str] = field(
        definition=_text(
            "The transcription factor's gene symbol as the source writes it.",
            "The source states no transcription factor for the row.",
        ),
        meaning=Omitted,
    )
    target: Field[str] = field(
        definition=_text(
            "The target gene's symbol as the source writes it.",
            "The source states no target gene for the row.",
        ),
        meaning=Omitted,
    )
    weight: Field[float] = field(
        definition=FieldDefinition(
            "The source's own confidence weight for the pair.",
            null_meaning="The source states no weight.",
        ),
        meaning=Omitted,
    )
    tf_category: Field[str] = field(
        definition=_text(
            "The source's category for the transcription factor.",
            "The source states no category.",
        ),
        meaning=Omitted,
    )
    resources: Field[str] = field(
        definition=_text(
            "The sets the merged source combined that assert the pair, joined as the "
            "source joins them.",
            "The source names no set.",
        ),
        meaning=Omitted,
    )
    pmid: Field[str] = field(
        definition=_text(
            "The literature identifiers the source joins for the pair.",
            "The source gives no reference.",
        ),
        meaning=Omitted,
    )
    sign_decision: Field[str] = field(
        definition=_text(
            "The source's own sign decision for the pair.",
            "The source states no sign.",
        ),
        meaning=Omitted,
    )
