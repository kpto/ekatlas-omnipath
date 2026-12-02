"""The kinase-substrate rows, as the file states them."""

from ekatlas import (
    Contract, Definition, Field, FieldDefinition, Limitation, Meaning, Omitted,
    Purpose, SourceRelation, SourceRelationOptions, field,
)

from project.asset.phosphopoint import PhosphoPoint


def _text(value: str, absence: str) -> FieldDefinition:
    return FieldDefinition(value, null_meaning=absence)


class PhosphoPointPairs(SourceRelation[PhosphoPoint]):
    options = SourceRelationOptions(
        name="phosphopoint_pairs",
        contract=Contract(
            definition=Definition(
                grain="one row per kinase and substrate the file relates",
                identity=("kinase", "substrate"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the kinase-substrate pairs the resource relates, one row per "
                    "pair, by the positions the file states them in.",
                    limitations=(
                        Limitation(
                            "The file states no header the reader can address, so the "
                            "fields are fixed by position."
                        ),
                    ),
                ),
            ),
        ),
    )

    # The file repeats a column name, so the fields are fixed by position.
    kinase: Field[str] = field(
        definition=_text("The kinase's gene symbol.", "The row states no kinase."),
        meaning=Omitted,
    )
    kinase_entrez: Field[str] = field(
        definition=_text("The kinase's gene identifier.", "The row states none."),
        meaning=Omitted,
    )
    substrate: Field[str] = field(
        definition=_text("The substrate's gene symbol.", "The row states no substrate."),
        meaning=Omitted,
    )
    substrate_entrez: Field[str] = field(
        definition=_text("The substrate's gene identifier.", "The row states none."),
        meaning=Omitted,
    )
    category: Field[str] = field(
        definition=_text(
            "The category the resource assigns the pair.",
            "The row states no category.",
        ),
        meaning=Omitted,
    )
