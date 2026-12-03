"""The preferred-identifier rows, as the file states them."""

from ekatlas import (
    Contract, Definition, Field, FieldDefinition, Limitation, Meaning, Omitted,
    Purpose, SourceRelation, SourceRelationOptions, field,
)

from project.asset.pubchem import Pubchem


def _text(value: str, absence: str) -> FieldDefinition:
    return FieldDefinition(value, null_meaning=absence)


class PubchemPreferredRows(SourceRelation[Pubchem]):
    options = SourceRelationOptions(
        name="pubchem_preferred_rows",
        contract=Contract(
            definition=Definition(
                grain="one row per identifier the file states",
                identity=("cid",),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the identifiers the file states, one row per identifier and "
                    "the preferred identifier it resolves to.",
                    limitations=(
                        Limitation(
                            "The file states no header; the two fields are fixed by "
                            "their position on each row."
                        ),
                    ),
                ),
            ),
        ),
    )

    cid: Field[str] = field(
        definition=_text(
            "The recorded identifier, from the first column.",
            "The row states no identifier.",
        ),
        meaning=Omitted,
    )
    preferred_cid: Field[str] = field(
        definition=_text(
            "The preferred identifier it resolves to, from the second column.",
            "The row states no preferred identifier.",
        ),
        meaning=Omitted,
    )
