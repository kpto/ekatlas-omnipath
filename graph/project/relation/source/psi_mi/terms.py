"""The vocabulary's terms, as the file states them."""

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

from project.asset.psi_mi import PsiMi


class PsiMiTerms(SourceRelation[PsiMi]):
    options = SourceRelationOptions(
        name="terms",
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
                            "A term's definition, synonyms and further parents are not "
                            "read."
                        ),
                    ),
                ),
            ),
        ),
    )

    # The ontology file states no header, so the fields are fixed by position.
    term_id: Field[str] = field(
        definition=FieldDefinition(
            "The term's identifier, from the stanza's id line.",
            null_meaning="The stanza states no identifier.",
        ),
        meaning=Omitted,
    )
    term_name: Field[str] = field(
        definition=FieldDefinition(
            "The term's name, from the stanza's name line.",
            null_meaning="The stanza states no name.",
        ),
        meaning=Omitted,
    )
    parent_id: Field[str] = field(
        definition=FieldDefinition(
            "The first parent the stanza states, if it states one.",
            null_meaning="The stanza states no parent.",
        ),
        meaning=Omitted,
    )
