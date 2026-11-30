"""The entry rows, as the XML states them."""

from ekatlas import (
    Contract, Definition, Field, FieldDefinition, Limitation, Meaning, Omitted,
    Purpose, SourceRelation, SourceRelationOptions, field,
)

from project.asset.interpro_entries import InterproEntries


def _text(value: str, absence: str) -> FieldDefinition:
    return FieldDefinition(value, null_meaning=absence)


class InterproEntryRows(SourceRelation[InterproEntries]):
    options = SourceRelationOptions(
        name="interpro_entries",
        contract=Contract(
            definition=Definition(grain="one row per entry", identity=("id",)),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the entries the document defines, one row per entry.",
                    limitations=(Limitation("An entry's abstract and members are not read."),),
                ),
            ),
        ),
    )

    id: Field[str] = field(
        definition=_text("The entry's identifier.", "The element states none."), meaning=Omitted
    )
    short_name: Field[str] = field(
        definition=_text("The entry's short name.", "The element states none."), meaning=Omitted
    )
    type: Field[str] = field(
        definition=_text("The entry's kind.", "The element states none."), meaning=Omitted
    )
