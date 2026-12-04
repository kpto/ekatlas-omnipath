"""The slim's terms, as the file states them."""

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

from project.asset.goslim_gen import GoslimGen


def _text(value: str, absence: str) -> FieldDefinition:
    return FieldDefinition(value, null_meaning=absence)


class GoslimTerms(SourceRelation[GoslimGen]):
    options = SourceRelationOptions(
        name="goslim_terms",
        contract=Contract(
            definition=Definition(
                grain="one row per term the slim states",
                identity=("term_id",),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the terms the slim states, one row per term, with the "
                    "identifier and name it writes.",
                    limitations=(
                        Limitation(
                            "The slim states no parent for its terms; a relation takes "
                            "the parent from the ontology the terms are defined in."
                        ),
                    ),
                ),
            ),
        ),
    )

    term_id: Field[str] = field(
        definition=_text("The term's identifier.", "The stanza states no identifier."),
        meaning=Omitted,
    )
    term_name: Field[str] = field(
        definition=_text("The term's name.", "The stanza states no name."),
        meaning=Omitted,
    )
    parent_id: Field[str] = field(
        definition=_text(
            "The first parent the stanza states.",
            "The stanza states no parent.",
        ),
        meaning=Omitted,
    )
