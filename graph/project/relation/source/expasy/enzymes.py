"""The enzyme records, as the nomenclature database states them."""

from ekatlas import (
    Contract, Definition, Field, FieldDefinition, Limitation, Meaning, Omitted,
    Purpose, SourceRelation, SourceRelationOptions, field,
)

from project.asset.expasy import Expasy


def _text(value: str, absence: str) -> FieldDefinition:
    return FieldDefinition(value, null_meaning=absence)


class ExpasyEnzymes(SourceRelation[Expasy]):
    options = SourceRelationOptions(
        name="expasy_enzymes",
        contract=Contract(
            definition=Definition(
                grain="one row per enzyme commission record",
                identity=("id",),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the enzyme commission records the database defines, one row per "
                    "record, with the name and alternate names it states.",
                    limitations=(
                        Limitation(
                            "A code that repeats in one record is joined into one value, "
                            "so the row states no order among the repeats."
                        ),
                    ),
                ),
            ),
        ),
    )

    id: Field[str] = field(
        definition=_text(
            "The enzyme commission number, from the record's ID line.",
            "The record states no number.",
        ),
        meaning=Omitted,
    )
    de: Field[str] = field(
        definition=_text(
            "The name, from the record's DE line.",
            "The record states no name.",
        ),
        meaning=Omitted,
    )
    an: Field[str] = field(
        definition=_text(
            "The alternate names, from the record's AN lines.",
            "The record states no alternate name.",
        ),
        meaning=Omitted,
    )
    ca: Field[str] = field(
        definition=_text(
            "The catalytic activity, from the record's CA lines.",
            "The record states no activity.",
        ),
        meaning=Omitted,
    )
    dr: Field[str] = field(
        definition=_text(
            "The cross-references, from the record's DR lines.",
            "The record states no cross-reference.",
        ),
        meaning=Omitted,
    )
