"""The target and accession rows, as the database states them."""

from ekatlas import (
    Contract, Definition, Field, FieldDefinition, Limitation, Meaning, Omitted,
    Purpose, SourceRelation, SourceRelationOptions, field,
)

from project.asset.chembl_targets import ChemblTargets


def _text(value: str, absence: str) -> FieldDefinition:
    return FieldDefinition(value, null_meaning=absence)


class ChemblTargetRows(SourceRelation[ChemblTargets]):
    options = SourceRelationOptions(
        name="chembl_targets",
        contract=Contract(
            definition=Definition(
                grain="one row per target identifier and accession",
                identity=("target", "accession"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the target identifiers and the accessions they name, one row per pair.",
                    limitations=(Limitation("A row is a mapping, not an activity."),),
                ),
            ),
        ),
    )

    target: Field[str] = field(
        definition=_text("The resource's target identifier.", "The row states none."), meaning=Omitted
    )
    accession: Field[str] = field(
        definition=_text("The protein accession.", "The row states none."), meaning=Omitted
    )
