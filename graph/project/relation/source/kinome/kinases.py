"""The kinase rows, as the workbook states them."""

from ekatlas import (
    Contract, Definition, Field, FieldDefinition, Limitation, Meaning, Omitted,
    Purpose, SourceRelation, SourceRelationOptions, field,
)

from project.asset.kinome import Kinome


def _text(value: str, absence: str) -> FieldDefinition:
    return FieldDefinition(value, null_meaning=absence)


class KinomeRows(SourceRelation[Kinome]):
    options = SourceRelationOptions(
        name="kinome_rows",
        contract=Contract(
            definition=Definition(
                grain="one row per kinase",
                identity=("name",),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the kinase rows the resource states, one row per kinase, with "
                    "the classification it assigns.",
                    limitations=(
                        Limitation(
                            "A row is the resource's own catalogue; it states no "
                            "evidence and no activity."
                        ),
                    ),
                ),
            ),
        ),
    )

    name: Field[str] = field(
        definition=_text(
            "The kinase's gene symbol.",
            "The row states no name.",
        ),
        meaning=Omitted,
    )
    group: Field[str] = field(
        definition=_text(
            "The group the resource assigns the kinase.",
            "The row states no group.",
        ),
        meaning=Omitted,
    )
    family: Field[str] = field(
        definition=_text(
            "The family the resource assigns the kinase.",
            "The row states no family.",
        ),
        meaning=Omitted,
    )
    subfamily: Field[str] = field(
        definition=_text(
            "The subfamily the resource assigns the kinase.",
            "The row states no subfamily.",
        ),
        meaning=Omitted,
    )
