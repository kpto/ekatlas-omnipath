"""The rename rows, as the file states them."""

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

from project.asset.elm_depr import ElmDepr


def _text(value: str, absence: str) -> FieldDefinition:
    return FieldDefinition(value, null_meaning=absence)


class ElmRenames(SourceRelation[ElmDepr]):
    options = SourceRelationOptions(
        name="elm_renames",
        contract=Contract(
            definition=Definition(
                grain="one row per identifier the resource states it renamed",
                identity=("renamed_from",),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the identifiers the resource states it renamed, one row per "
                    "old and new identifier.",
                    limitations=(
                        Limitation(
                            "The resource states the identifiers only and no reason or "
                            "date for the rename."
                        ),
                    ),
                ),
            ),
        ),
    )

    renamed_from: Field[str] = field(
        definition=_text(
            "The identifier the resource states it superseded.",
            "The row states no old identifier.",
        ),
        meaning=Omitted,
    )
    renamed_to: Field[str] = field(
        definition=_text(
            "The identifier the resource states it now uses.",
            "The row states no new identifier.",
        ),
        meaning=Omitted,
    )
