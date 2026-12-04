"""The topology rows, as the document states them."""

from ekatlas import (
    Contract, Definition, Field, FieldDefinition, Limitation, Meaning, Omitted,
    Purpose, SourceRelation, SourceRelationOptions, field,
)

from project.asset.topdb import Topdb


def _text(value: str, absence: str) -> FieldDefinition:
    return FieldDefinition(value, null_meaning=absence)


class TopdbEntries(SourceRelation[Topdb]):
    options = SourceRelationOptions(
        name="topdb_entries",
        contract=Contract(
            definition=Definition(
                grain="one row per entry the document states",
                identity=("ID",),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the entries the document states, one row per entry with its "
                    "name and the topology class the database states.",
                    limitations=(
                        Limitation(
                            "The entry's regions and structures are not read."
                        ),
                    ),
                ),
            ),
        ),
    )

    ID: Field[str] = field(
        name="ID",
        definition=_text(
            "The entry's own name.",
            "The entry states no name.",
        ),
        meaning=Omitted,
    )
    type: Field[str] = field(
        name="type",
        definition=_text(
            "The topology class the database states.",
            "The entry states no topology.",
        ),
        meaning=Omitted,
    )
