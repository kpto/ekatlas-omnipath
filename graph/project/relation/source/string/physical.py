"""The scored physical pair rows, as the resource states them."""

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

from project.asset.string import String


def _text(value: str, absence: str) -> FieldDefinition:
    return FieldDefinition(value, null_meaning=absence)


class StringPhysical(SourceRelation[String]):
    options = SourceRelationOptions(
        name="physical_links",
        contract=Contract(
            definition=Definition(
                grain="one row per protein pair the resource scores as physical",
                identity=("protein1", "protein2"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the protein pairs the resource scores as physically "
                    "interacting, one row per pair with its evidence channels.",
                    limitations=(
                        Limitation(
                            "A row is the resource's consolidated score, not one "
                            "observation and not one publication."
                        ),
                    ),
                ),
            ),
        ),
    )

    protein_a: Field[str] = field(
        name="protein1",
        definition=_text(
            "The first protein's identifier with its species prefix.",
            "The row states no first protein.",
        ),
        meaning=Omitted,
    )
    protein_b: Field[str] = field(
        name="protein2",
        definition=_text(
            "The second protein's identifier with its species prefix.",
            "The row states no second protein.",
        ),
        meaning=Omitted,
    )
    experimental: Field[str] = field(
        definition=_text(
            "The experimental channel score the resource states.",
            "The row states no experimental score.",
        ),
        meaning=Omitted,
    )
    database: Field[str] = field(
        definition=_text(
            "The database channel score the resource states.",
            "The row states no database score.",
        ),
        meaning=Omitted,
    )
    textmining: Field[str] = field(
        definition=_text(
            "The text-mining channel score the resource states.",
            "The row states no text-mining score.",
        ),
        meaning=Omitted,
    )
    combined_score: Field[str] = field(
        definition=_text(
            "The combined score the resource states for the pair.",
            "The row states no combined score.",
        ),
        meaning=Omitted,
    )
