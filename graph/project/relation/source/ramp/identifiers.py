"""The metabolite identifier rows, as the database states them."""

from ekatlas import (
    Contract, Definition, Field, FieldDefinition, Limitation, Meaning, Omitted,
    Purpose, SourceRelation, SourceRelationOptions, field,
)

from project.asset.ramp import Ramp


def _text(value: str, absence: str) -> FieldDefinition:
    return FieldDefinition(value, null_meaning=absence)


class RampIdentifiers(SourceRelation[Ramp]):
    options = SourceRelationOptions(
        name="ramp_identifiers",
        contract=Contract(
            definition=Definition(
                grain="one row per metabolite and chemical identifier",
                identity=("ramp_id", "identifier"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the chemical identifiers the resource states, one row per "
                    "metabolite and identifier.",
                    limitations=(Limitation("A row is a mapping, not a measurement."),),
                ),
            ),
        ),
    )

    ramp_id: Field[str] = field(
        definition=_text("The resource's metabolite key.", "The row states none."), meaning=Omitted
    )
    identifier: Field[str] = field(
        definition=_text("The chemical identifier with its system prefix.", "The row states none."),
        meaning=Omitted,
    )
