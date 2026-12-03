"""The human localization rows, as the file states them."""

from ekatlas import (
    Contract, Definition, Field, FieldDefinition, Limitation, Meaning, Omitted,
    Purpose, SourceRelation, SourceRelationOptions, field,
)

from project.asset.compartments import Compartments


def _text(value: str, absence: str) -> FieldDefinition:
    return FieldDefinition(value, null_meaning=absence)


class CompartmentsHumanRows(SourceRelation[Compartments]):
    options = SourceRelationOptions(
        name="compartments_human_rows",
        contract=Contract(
            definition=Definition(
                grain="one row per protein and vocabulary term the file states",
                identity=("symbol", "go_id"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the compartments the file states, one row per protein and "
                    "term with the term's name and the confidence.",
                    limitations=(
                        Limitation(
                            "The file states no header, so the fields are fixed by "
                            "their position."
                        ),
                    ),
                ),
            ),
        ),
    )

    entity_id: Field[str] = field(
        definition=_text(
            "The identifier the resource states the row against.",
            "The row states no identifier.",
        ),
        meaning=Omitted,
    )
    symbol: Field[str] = field(
        definition=_text(
            "The protein's symbol.",
            "The row states no symbol.",
        ),
        meaning=Omitted,
    )
    go_id: Field[str] = field(
        definition=_text(
            "The term's vocabulary identifier.",
            "The row states no identifier.",
        ),
        meaning=Omitted,
    )
    go_term: Field[str] = field(
        definition=_text(
            "The term's name.",
            "The row states no term name.",
        ),
        meaning=Omitted,
    )
    score: Field[float] = field(
        definition=FieldDefinition(
            "The resource's integrated confidence for the row.",
            null_meaning="The row states no confidence.",
        ),
        meaning=Omitted,
    )
