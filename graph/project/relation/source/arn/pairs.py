"""The interaction rows, as the resource states them."""

from ekatlas import (
    Contract, Definition, Field, FieldDefinition, Limitation, Meaning, Omitted,
    Purpose, SourceRelation, SourceRelationOptions, field,
)

from project.asset.arn import Arn


def _text(value: str, absence: str) -> FieldDefinition:
    return FieldDefinition(value, null_meaning=absence)


class ArnRows(SourceRelation[Arn]):
    options = SourceRelationOptions(
        name="arn_rows",
        contract=Contract(
            definition=Definition(
                grain="one row per pair the resource records",
                identity=("protein_a", "protein_b", "reference"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the interaction rows the resource states, one row per pair, "
                    "with the two accessions, the evidence features and the reference.",
                    limitations=(
                        Limitation(
                            "The file states no header, so the fields are fixed by "
                            "position.",
                        ),
                    ),
                ),
            ),
        ),
    )

    protein_a: Field[str] = field(
        name="protein_a",
        definition=_text(
            "The first protein's accession.",
            "The row states no first accession.",
        ),
        meaning=Omitted,
    )
    protein_b: Field[str] = field(
        name="protein_b",
        definition=_text(
            "The second protein's accession.",
            "The row states no second accession.",
        ),
        meaning=Omitted,
    )
    feature_3: Field[str] = field(
        name="feature_3",
        definition=_text(
            "An evidence feature the resource states by position.",
            "The row states none.",
        ),
        meaning=Omitted,
    )
    feature_4: Field[str] = field(
        name="feature_4",
        definition=_text(
            "An evidence feature the resource states by position.",
            "The row states none.",
        ),
        meaning=Omitted,
    )
    feature_5: Field[str] = field(
        name="feature_5",
        definition=_text(
            "An evidence feature the resource states by position.",
            "The row states none.",
        ),
        meaning=Omitted,
    )
    feature_6: Field[str] = field(
        name="feature_6",
        definition=_text(
            "An evidence feature the resource states by position.",
            "The row states none.",
        ),
        meaning=Omitted,
    )
    feature_7: Field[str] = field(
        name="feature_7",
        definition=_text(
            "An evidence feature the resource states by position.",
            "The row states none.",
        ),
        meaning=Omitted,
    )
    reference: Field[str] = field(
        definition=_text(
            "The publication the resource cites.",
            "The row cites no publication.",
        ),
        meaning=Omitted,
    )
    spare: Field[str] = field(
        definition=_text(
            "A trailing field the resource states.",
            "The row states none.",
        ),
        meaning=Omitted,
    )
