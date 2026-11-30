"""The motif instance rows, as the resource states them."""

from ekatlas import (
    Contract, Definition, Field, FieldDefinition, Limitation, Meaning, Omitted,
    Purpose, SourceRelation, SourceRelationOptions, field,
)

from project.asset.elm_inst import ElmInst


def _text(value: str, absence: str) -> FieldDefinition:
    return FieldDefinition(value, null_meaning=absence)


class ElmInstances(SourceRelation[ElmInst]):
    options = SourceRelationOptions(
        name="elm_instances",
        contract=Contract(
            definition=Definition(grain="one row per motif instance", identity=("accession", "elmidentifier", "start", "end")),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the motif instances the resource states, one row per instance.",
                    limitations=(Limitation("A row's references are not read."),),
                ),
            ),
        ),
    )

    accession: Field[str] = field(
        definition=_text("The instance's accession.", "The row states none."), meaning=Omitted
    )
    elm_identifier: Field[str] = field(
        name="elmidentifier",
        definition=_text("The class's identifier.", "The row states none."), meaning=Omitted
    )
    primary_acc: Field[str] = field(
        definition=_text("The protein's accession.", "The row states none."), meaning=Omitted
    )
    start: Field[str] = field(
        definition=_text("The instance's first position.", "The row states none."), meaning=Omitted
    )
    end: Field[str] = field(
        definition=_text("The instance's last position.", "The row states none."), meaning=Omitted
    )
