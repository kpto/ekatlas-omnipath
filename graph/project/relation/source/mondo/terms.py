"""The disease ontology's terms, as the file states them."""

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

from project.asset.mondo import Mondo


def _text(value: str, absence: str) -> FieldDefinition:
    return FieldDefinition(value, null_meaning=absence)


class MondoTerms(SourceRelation[Mondo]):
    options = SourceRelationOptions(
        name="mondo_terms",
        contract=Contract(
            definition=Definition(
                grain="one row per term the vocabulary defines",
                identity=("term_id",),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the vocabulary's terms, one row per term, with the name and "
                    "first parent it states.",
                    limitations=(
                        Limitation(
                            "A term's definition, synonyms, cross-references and further "
                            "parents are not read."
                        ),
                    ),
                ),
            ),
        ),
    )

    term_id: Field[str] = field(
        definition=_text(
            "The term's identifier, from the stanza's id line.",
            "The stanza states no identifier.",
        ),
        meaning=Omitted,
    )
    term_name: Field[str] = field(
        definition=_text(
            "The term's name, from the stanza's name line.",
            "The stanza states no name.",
        ),
        meaning=Omitted,
    )
    parent_id: Field[str] = field(
        definition=_text(
            "The first parent the stanza states, if it states one.",
            "The stanza states no parent.",
        ),
        meaning=Omitted,
    )
