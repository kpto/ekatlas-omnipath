"""The interaction rows, as the export states them."""

from ekatlas import (
    Contract, Definition, Field, FieldDefinition, Limitation, Meaning, Omitted,
    Purpose, SourceRelation, SourceRelationOptions, field,
)

from project.asset.mppi import Mppi


def _text(value: str, absence: str) -> FieldDefinition:
    return FieldDefinition(value, null_meaning=absence)


class MppiRows(SourceRelation[Mppi]):
    options = SourceRelationOptions(
        name="mppi_rows",
        contract=Contract(
            definition=Definition(
                grain="one row per interaction element",
                identity=("pmid", "acc_1", "acc_2", "method_id"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the interactions the database states, one row per element, "
                    "with the two participants' Swiss-Prot references, the method and "
                    "the reference.",
                    limitations=(
                        Limitation(
                            "The participants are read by their position in the "
                            "interaction's list."
                        ),
                    ),
                ),
            ),
        ),
    )

    pmid: Field[str] = field(
        definition=_text(
            "The publication identifier the experiment states.",
            "The experiment gives no reference.",
        ),
        meaning=Omitted,
    )
    method_id: Field[str] = field(
        definition=_text(
            "The detection method's vocabulary identifier, as the export states it.",
            "The experiment states no method.",
        ),
        meaning=Omitted,
    )
    method_label: Field[str] = field(
        definition=_text(
            "The detection method's name.",
            "The experiment states no method name.",
        ),
        meaning=Omitted,
    )
    acc_1: Field[str] = field(
        definition=_text(
            "The first participant's cross-reference identifier.",
            "The first participant states no identifier.",
        ),
        meaning=Omitted,
    )
    db_1: Field[str] = field(
        definition=_text(
            "The database the first participant's cross-reference names.",
            "The first participant states no database.",
        ),
        meaning=Omitted,
    )
    tax_1: Field[str] = field(
        definition=_text(
            "The organism the first participant states.",
            "The first participant states no organism.",
        ),
        meaning=Omitted,
    )
    acc_2: Field[str] = field(
        definition=_text(
            "The second participant's cross-reference identifier.",
            "The second participant states no identifier.",
        ),
        meaning=Omitted,
    )
    db_2: Field[str] = field(
        definition=_text(
            "The database the second participant's cross-reference names.",
            "The second participant states no database.",
        ),
        meaning=Omitted,
    )
    tax_2: Field[str] = field(
        definition=_text(
            "The organism the second participant states.",
            "The second participant states no organism.",
        ),
        meaning=Omitted,
    )
