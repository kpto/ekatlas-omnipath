"""The pathway-weight rows, as the data frame states them."""

from ekatlas import (
    Contract, Definition, Field, FieldDefinition, Limitation, Meaning, Omitted,
    Purpose, SourceRelation, SourceRelationOptions, field,
)

from project.asset.progeny import Progeny


def _text(value: str, absence: str) -> FieldDefinition:
    return FieldDefinition(value, null_meaning=absence)


class ProgenyRows(SourceRelation[Progeny]):
    options = SourceRelationOptions(
        name="progeny_rows",
        contract=Contract(
            definition=Definition(
                grain="one row per gene and pathway the data frame states",
                identity=("gene", "pathway"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the pathway weights the data frame states, one row per gene "
                    "and pathway, with the weight and the p-value.",
                    limitations=(
                        Limitation(
                            "The frame states one file per organism; the graph reads "
                            "the human file."
                        ),
                    ),
                ),
            ),
        ),
    )

    gene: Field[str] = field(
        definition=_text(
            "The gene's symbol.",
            "The row states no gene.",
        ),
        meaning=Omitted,
    )
    pathway: Field[str] = field(
        definition=_text(
            "The pathway the weight is stated for.",
            "The row states no pathway.",
        ),
        meaning=Omitted,
    )
    weight: Field[float] = field(
        definition=FieldDefinition(
            "The weight the resource states for the gene and pathway.",
            null_meaning="The row states no weight.",
        ),
        meaning=Omitted,
    )
    p_value: Field[float] = field(
        definition=FieldDefinition(
            "The p-value the resource states for the gene and pathway.",
            null_meaning="The row states no p-value.",
        ),
        meaning=Omitted,
    )
