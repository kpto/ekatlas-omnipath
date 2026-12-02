"""The entity names and their members, as the map states them."""

from ekatlas import (
    Contract, Definition, Field, FieldDefinition, Limitation, Meaning, Omitted,
    Purpose, SourceRelation, SourceRelationOptions, field,
)

from project.asset.acsn_names import AcsnNames


def _text(value: str, absence: str) -> FieldDefinition:
    return FieldDefinition(value, null_meaning=absence)


class AcsnNameRows(SourceRelation[AcsnNames]):
    options = SourceRelationOptions(
        name="acsn_names",
        contract=Contract(
            definition=Definition(
                grain="one row per entity name the map uses",
                identity=("set_id",),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the entity names the map uses, one row per name, with the gene "
                    "symbols it stands for.",
                    limitations=(
                        Limitation(
                            "An entity may be a single gene or a family; the members are "
                            "a list the graph expands in a relation."
                        ),
                    ),
                ),
            ),
        ),
    )

    set_id: Field[str] = field(
        definition=_text(
            "The entity name the map uses.",
            "The line states no name.",
        ),
        meaning=Omitted,
    )
    description: Field[str] = field(
        definition=_text(
            "The description the name line carries.",
            "The line states no description.",
        ),
        meaning=Omitted,
    )
    members: Field[str] = field(
        definition=_text(
            "The gene symbols the entity stands for, one tab-separated member each.",
            "The line lists no member.",
        ),
        meaning=Omitted,
    )
