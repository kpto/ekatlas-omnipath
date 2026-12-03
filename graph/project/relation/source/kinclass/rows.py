"""The kinase-classification rows, as the file states them."""

from ekatlas import (
    Contract, Definition, Field, FieldDefinition, Limitation, Meaning, Omitted,
    Purpose, SourceRelation, SourceRelationOptions, field,
)

from project.asset.kinclass import Kinclass


def _text(value: str, absence: str) -> FieldDefinition:
    return FieldDefinition(value, null_meaning=absence)


class KinclassRows(SourceRelation[Kinclass]):
    options = SourceRelationOptions(
        name="kinclass_rows",
        contract=Contract(
            definition=Definition(
                grain="one row per kinase the file states",
                identity=("name",),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the kinases the file classifies, one row per kinase with its "
                    "group, its family and its subfamily.",
                    limitations=(
                        Limitation(
                            "The file states a prose header above its field header, so "
                            "the fields are fixed by their position on each row."
                        ),
                    ),
                ),
            ),
        ),
    )

    name: Field[str] = field(
        definition=_text(
            "The kinase's symbol.",
            "The row states no symbol.",
        ),
        meaning=Omitted,
    )
    accession: Field[str] = field(
        definition=_text(
            "The kinase's own identifier in the resource.",
            "The row states no identifier.",
        ),
        meaning=Omitted,
    )
    group: Field[str] = field(
        definition=_text(
            "The group the resource places the kinase in.",
            "The row states no group.",
        ),
        meaning=Omitted,
    )
    family: Field[str] = field(
        definition=_text(
            "The family the resource places the kinase in.",
            "The row states no family.",
        ),
        meaning=Omitted,
    )
    subfamily: Field[str] = field(
        definition=_text(
            "The subfamily the resource places the kinase in.",
            "The row states no subfamily.",
        ),
        meaning=Omitted,
    )
