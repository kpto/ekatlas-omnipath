"""The identifier-pair rows, as the file states them."""

from ekatlas import (
    Contract, Definition, Field, FieldDefinition, Limitation, Meaning, Omitted,
    Purpose, SourceRelation, SourceRelationOptions, field,
)

from project.asset.unichem import Unichem


def _text(value: str, absence: str) -> FieldDefinition:
    return FieldDefinition(value, null_meaning=absence)


class UnichemCrossReferences(SourceRelation[Unichem]):
    options = SourceRelationOptions(
        name="unichem_cross_references",
        contract=Contract(
            definition=Definition(
                grain="one row per identifier pair the file states",
                identity=("from_identifier", "to_identifier"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the identifier pairs the file states, one row per pair "
                    "with the identifier in each of the two source databases.",
                    limitations=(
                        Limitation(
                            "The file states its two systems in a header line and "
                            "not on each row, so the fields are fixed by their "
                            "position."
                        ),
                    ),
                ),
            ),
        ),
    )

    from_identifier: Field[str] = field(
        definition=_text(
            "The identifier in the hub's first source.",
            "The row states no first identifier.",
        ),
        meaning=Omitted,
    )
    to_identifier: Field[str] = field(
        definition=_text(
            "The identifier in the hub's second source.",
            "The row states no second identifier.",
        ),
        meaning=Omitted,
    )
