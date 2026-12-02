"""The topology prediction rows, as the predictor states them."""

from ekatlas import (
    Contract, Definition, Field, FieldDefinition, Limitation, Meaning, Omitted,
    Purpose, SourceRelation, SourceRelationOptions, field,
)

from project.asset.phobius import Phobius


def _text(value: str, absence: str) -> FieldDefinition:
    return FieldDefinition(value, null_meaning=absence)


class PhobiusRows(SourceRelation[Phobius]):
    options = SourceRelationOptions(
        name="phobius_rows",
        contract=Contract(
            definition=Definition(
                grain="one row per protein the predictor states",
                identity=("uniprot_ac",),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the topology rows the predictor states, one row per protein, "
                    "with the segment count and the signal-peptide flag.",
                    limitations=(
                        Limitation(
                            "The prediction is the predictor's own output, not a "
                            "measurement."
                        ),
                    ),
                ),
            ),
        ),
    )

    uniprot_ac: Field[str] = field(
        name="uniprot_ac",
        definition=_text(
            "The protein's accession.",
            "The row states no accession.",
        ),
        meaning=Omitted,
    )
    tm: Field[str] = field(
        definition=_text(
            "The number of transmembrane segments predicted.",
            "The row states no count.",
        ),
        meaning=Omitted,
    )
    sp: Field[str] = field(
        definition=_text(
            "Whether a signal peptide is predicted.",
            "The row states no flag.",
        ),
        meaning=Omitted,
    )
    prediction: Field[str] = field(
        definition=_text(
            "The topology string the predictor states.",
            "The row states no string.",
        ),
        meaning=Omitted,
    )
