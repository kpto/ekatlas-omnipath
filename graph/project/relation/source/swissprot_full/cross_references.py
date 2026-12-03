"""The entry cross-reference rows, as the file states them."""

from ekatlas import (
    Contract, Definition, Field, FieldDefinition, Limitation, Meaning, Omitted,
    Purpose, SourceRelation, SourceRelationOptions, field,
)

from project.asset.swissprot_full import SwissprotFull


def _text(value: str, absence: str) -> FieldDefinition:
    return FieldDefinition(value, null_meaning=absence)


class SwissprotCrossReferences(SourceRelation[SwissprotFull]):
    options = SourceRelationOptions(
        name="swissprot_cross_references",
        contract=Contract(
            definition=Definition(
                grain="one row per entry and cross-reference the file states",
                identity=("accession", "system", "value"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the cross-references the file states, one row per entry and "
                    "reference, with the entry's accession, the system and the "
                    "identifier it states.",
                    limitations=(
                        Limitation(
                            "The file states many lines per entry and many systems; "
                            "the graph reads the accession and the systems the asset "
                            "names."
                        ),
                    ),
                ),
            ),
        ),
    )

    accession: Field[str] = field(
        definition=_text(
            "The entry's primary accession.",
            "The entry states no accession.",
        ),
        meaning=Omitted,
    )
    system: Field[str] = field(
        definition=_text(
            "The system the cross-reference is stated in.",
            "The row states no system.",
        ),
        meaning=Omitted,
    )
    value: Field[str] = field(
        definition=_text(
            "The identifier the entry states in that system.",
            "The row states no identifier.",
        ),
        meaning=Omitted,
    )
