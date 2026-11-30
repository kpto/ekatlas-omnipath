"""The motif class rows, as the resource states them."""

from ekatlas import (
    Contract, Definition, Field, FieldDefinition, Limitation, Meaning, Omitted,
    Purpose, SourceRelation, SourceRelationOptions, field,
)

from project.asset.elm_class import ElmClass


def _text(value: str, absence: str) -> FieldDefinition:
    return FieldDefinition(value, null_meaning=absence)


class ElmClasses(SourceRelation[ElmClass]):
    options = SourceRelationOptions(
        name="elm_classes",
        contract=Contract(
            definition=Definition(grain="one row per motif class", identity=("elmidentifier",)),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the motif classes the resource defines, one row per class.",
                    limitations=(Limitation("A class's pattern is not read."),),
                ),
            ),
        ),
    )

    accession: Field[str] = field(
        definition=_text("The class's accession.", "The row states none."), meaning=Omitted
    )
    elm_identifier: Field[str] = field(
        name="elmidentifier",
        definition=_text("The class's identifier.", "The row states none."), meaning=Omitted
    )
    functional_site_name: Field[str] = field(
        name="functionalsitename",
        definition=_text("The class's name.", "The row states none."), meaning=Omitted
    )
