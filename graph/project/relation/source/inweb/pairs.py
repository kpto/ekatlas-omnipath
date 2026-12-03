"""The interaction rows, as the serialised object states them."""

from ekatlas import (
    Contract, Definition, Field, FieldDefinition, Limitation, Meaning, Omitted,
    Purpose, SourceRelation, SourceRelationOptions, field,
)

from project.asset.inweb import Inweb


def _text(value: str, absence: str) -> FieldDefinition:
    return FieldDefinition(value, null_meaning=absence)


class InwebRows(SourceRelation[Inweb]):
    options = SourceRelationOptions(
        name="inweb_rows",
        contract=Contract(
            definition=Definition(
                grain="one row per gene pair and contributing set",
                identity=("gene1", "gene2", "source"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the interaction rows the resource states, one row per gene "
                    "pair, with the score and the set it states.",
                    limitations=(
                        Limitation(
                            "The two sides are read by the columns the object names "
                            "for them; the resource states no direction."
                        ),
                    ),
                ),
            ),
        ),
    )

    gene1: Field[str] = field(
        name="gene1",
        definition=_text(
            "The first gene's symbol.",
            "The row states no first symbol.",
        ),
        meaning=Omitted,
    )
    gene2: Field[str] = field(
        name="gene2",
        definition=_text(
            "The second gene's symbol.",
            "The row states no second symbol.",
        ),
        meaning=Omitted,
    )
    score: Field[float] = field(
        definition=FieldDefinition(
            "The resource's own confidence score for the pair.",
            null_meaning="The row states no score.",
        ),
        meaning=Omitted,
    )
    source: Field[str] = field(
        definition=_text(
            "The contributing set the resource attributes the pair to.",
            "The row names no set.",
        ),
        meaning=Omitted,
    )
