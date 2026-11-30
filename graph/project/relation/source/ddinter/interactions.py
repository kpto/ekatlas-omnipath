"""The drug interaction rows, as the tables state them."""

from ekatlas import (
    Contract,
    Definition,
    Field,
    FieldDefinition,
    Limitation,
    Meaning,
    Omitted,
    Purpose,
    SourceRelation,
    SourceRelationOptions,
    field,
)

from project.asset.ddinter import Ddinter


def _text(value: str, absence: str) -> FieldDefinition:
    return FieldDefinition(value, null_meaning=absence)


class DdinterInteractions(SourceRelation[Ddinter]):
    options = SourceRelationOptions(
        name="drug_interactions",
        contract=Contract(
            definition=Definition(
                grain="one row per drug pair and severity",
                identity=("ddinterid_a", "ddinterid_b", "level"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the drug pairs the resource records, one row per pair and "
                    "severity.",
                    limitations=(
                        Limitation(
                            "A row is the resource's own curation; it states no "
                            "mechanism and no reference."
                        ),
                    ),
                ),
            ),
        ),
    )

    ddinterid_a: Field[str] = field(
        definition=_text(
            "The first drug's identifier in the resource.",
            "The row states no identifier for the first drug.",
        ),
        meaning=Omitted,
    )
    drug_a: Field[str] = field(
        definition=_text(
            "The first drug's name.",
            "The row states no name for the first drug.",
        ),
        meaning=Omitted,
    )
    ddinterid_b: Field[str] = field(
        definition=_text(
            "The second drug's identifier in the resource.",
            "The row states no identifier for the second drug.",
        ),
        meaning=Omitted,
    )
    drug_b: Field[str] = field(
        definition=_text(
            "The second drug's name.",
            "The row states no name for the second drug.",
        ),
        meaning=Omitted,
    )
    level: Field[str] = field(
        definition=_text(
            "The severity the resource states for the pair.",
            "The row states no severity.",
        ),
        meaning=Omitted,
    )
