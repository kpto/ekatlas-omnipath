"""The chemical vocabulary's terms, as the file states them."""

from ekatlas import (
    Contract, Definition, Field, FieldDefinition, Limitation, Meaning, Omitted,
    Purpose, SourceRelation, SourceRelationOptions, field,
)

from project.asset.chebi import Chebi


def _text(value: str, absence: str) -> FieldDefinition:
    return FieldDefinition(value, null_meaning=absence)


class ChebiTerms(SourceRelation[Chebi]):
    options = SourceRelationOptions(
        name="chebi_terms",
        contract=Contract(
            definition=Definition(
                grain="one row per term the vocabulary defines",
                identity=("term_id",),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the terms the vocabulary defines, one row per term, with the "
                    "identifier, the name and the first parent the file states.",
                    limitations=(
                        Limitation(
                            "A term's remaining tags are not read, so its definition "
                            "and its synonyms are absent."
                        ),
                    ),
                ),
            ),
        ),
    )

    term_id: Field[str] = field(
        definition=_text("The term's identifier.", "The stanza states none."),
        meaning=Omitted,
    )
    term_name: Field[str] = field(
        definition=_text("The term's name.", "The stanza states none."),
        meaning=Omitted,
    )
    parent_id: Field[str] = field(
        definition=_text(
            "The first parent the term states.",
            "The stanza states no parent.",
        ),
        meaning=Omitted,
    )
