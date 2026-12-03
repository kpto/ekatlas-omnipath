"""The interacting protein pairs, as the file states them."""

from ekatlas import (
    Contract, Definition, Field, FieldDefinition, Limitation, Meaning, Omitted,
    Purpose, SourceRelation, SourceRelationOptions, field,
)

from project.asset.death import Death


def _text(value: str, absence: str) -> FieldDefinition:
    return FieldDefinition(value, null_meaning=absence)


class DeathPairs(SourceRelation[Death]):
    options = SourceRelationOptions(
        name="death_pairs",
        contract=Contract(
            definition=Definition(
                grain="one row per interacting protein pair the file states",
                identity=("proteina", "proteinb", "references"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the interacting protein pairs the file records, one row "
                    "per pair with each partner's symbol, the methods and the "
                    "references.",
                    limitations=(
                        Limitation(
                            "The file states each partner as a symbol and no system, "
                            "so the graph reads the symbol as stated."
                        ),
                    ),
                ),
            ),
        ),
    )

    proteina: Field[str] = field(
        definition=_text(
            "The first partner's symbol.",
            "The row states no first symbol.",
        ),
        meaning=Omitted,
    )
    proteinb: Field[str] = field(
        definition=_text(
            "The second partner's symbol.",
            "The row states no second symbol.",
        ),
        meaning=Omitted,
    )
    methods: Field[str] = field(
        definition=_text(
            "The methods the file lists for the pair.",
            "The row states no method.",
        ),
        meaning=Omitted,
    )
    references: Field[str] = field(
        definition=_text(
            "The publications the file cites for the pair.",
            "The row cites no publication.",
        ),
        meaning=Omitted,
    )
