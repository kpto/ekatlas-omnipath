"""The vocabulary's preferred terms, as the file states them."""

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

from project.asset.sider_meddra import SiderMeddra


def _text(value: str, absence: str) -> FieldDefinition:
    return FieldDefinition(value, null_meaning=absence)


class MeddraTerms(SourceRelation[SiderMeddra]):
    options = SourceRelationOptions(
        name="meddra_terms",
        contract=Contract(
            definition=Definition(
                grain="one row per concept and term type",
                identity=("concept_id", "term_type"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the vocabulary's terms, one row per concept and term type.",
                    limitations=(
                        Limitation(
                            "A row states a term's name and code, not its definition or "
                            "its parents."
                        ),
                    ),
                ),
            ),
        ),
    )

    # The file states no header, so the fields are fixed by position.
    concept_id: Field[str] = field(
        definition=_text(
            "The concept's identifier.",
            "The row states no concept identifier.",
        ),
        meaning=Omitted,
    )
    term_type: Field[str] = field(
        definition=_text(
            "The kind of term the row states.",
            "The row states no term kind.",
        ),
        meaning=Omitted,
    )
    numeric_code: Field[str] = field(
        definition=_text(
            "The concept's numeric code.",
            "The row states no numeric code.",
        ),
        meaning=Omitted,
    )
    term_name: Field[str] = field(
        definition=_text(
            "The term's name as the vocabulary writes it.",
            "The row states no name.",
        ),
        meaning=Omitted,
    )
