"""The interaction rows, as the file states them."""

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

from project.asset.adhesome import Adhesome


def _text(value: str, absence: str) -> FieldDefinition:
    return FieldDefinition(value, null_meaning=absence)


class AdhesomeInteractions(SourceRelation[Adhesome]):
    options = SourceRelationOptions(
        name="adhesome_interactions",
        contract=Contract(
            definition=Definition(
                grain="one row per pair, mechanism, effect and publication",
                identity=("source", "target", "effect", "type", "pmid", "data_source"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the binding, activation and inhibition rows the resource "
                    "states, one row per pair, mechanism, effect and publication.",
                    limitations=(
                        Limitation(
                            "A row states a mechanism word and an effect code; the two "
                            "are not always consistent, so the row keeps both as the "
                            "resource writes them."
                        ),
                    ),
                ),
            ),
        ),
    )

    source: Field[str] = field(
        definition=_text(
            "The first protein's gene symbol.",
            "The row states no first protein.",
        ),
        meaning=Omitted,
    )
    target: Field[str] = field(
        definition=_text(
            "The second protein's gene symbol.",
            "The row states no second protein.",
        ),
        meaning=Omitted,
    )
    effect: Field[str] = field(
        definition=_text(
            "The effect code the resource records: '0', '+' or '_'.",
            "The row states no effect.",
        ),
        meaning=Omitted,
    )
    type: Field[str] = field(
        definition=_text(
            "The mechanism word the resource records for the pair.",
            "The row states no mechanism.",
        ),
        meaning=Omitted,
    )
    pmid: Field[str] = field(
        definition=_text(
            "The publication identifier the resource records.",
            "The row records no publication.",
        ),
        meaning=Omitted,
    )
    data_source: Field[str] = field(
        definition=_text(
            "The database the resource attributes the row to.",
            "The row attributes no database.",
        ),
        meaning=Omitted,
    )
