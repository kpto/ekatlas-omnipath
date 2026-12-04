"""The association rows, as the XML document states them."""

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

from project.asset.lncrnadb import Lncrnadb


def _text(value: str, absence: str) -> FieldDefinition:
    return FieldDefinition(value, null_meaning=absence)


class LncrnadbAssociations(SourceRelation[Lncrnadb]):
    options = SourceRelationOptions(
        name="lncrnadb_associations",
        contract=Contract(
            definition=Definition(
                grain="one row per entry the document states",
                identity=("id",),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the entries the document states, one row per long non-coding "
                    "RNA, with its organism, the component it associates and the "
                    "free-text statement.",
                    limitations=(
                        Limitation(
                            "An entry may state several associations; the row carries "
                            "the first, because the decoder reads one element per entry."
                        ),
                    ),
                ),
            ),
        ),
    )

    id: Field[str] = field(
        definition=_text("The entry's own identifier.", "The entry states no identifier."),
        meaning=Omitted,
    )
    lncrna: Field[str] = field(
        definition=_text(
            "The long non-coding RNA the entry names.",
            "The entry names no RNA.",
        ),
        meaning=Omitted,
    )
    alias: Field[str] = field(
        definition=_text("The RNA's aliases.", "The entry states no alias."),
        meaning=Omitted,
    )
    biotype: Field[str] = field(
        definition=_text("The RNA's biotype.", "The entry states no biotype."),
        meaning=Omitted,
    )
    species: Field[str] = field(
        definition=_text(
            "The organism the entry states for the RNA.",
            "The entry states no organism.",
        ),
        meaning=Omitted,
    )
    component_type: Field[str] = field(
        definition=_text(
            "The kind of the component the entry associates.",
            "The entry states no component kind.",
        ),
        meaning=Omitted,
    )
    component: Field[str] = field(
        definition=_text(
            "The name of the component the entry associates with the RNA.",
            "The entry names no component.",
        ),
        meaning=Omitted,
    )
    description: Field[str] = field(
        definition=_text(
            "The free-text statement the entry makes about the association.",
            "The entry states no description.",
        ),
        meaning=Omitted,
    )
    pubmed: Field[str] = field(
        definition=_text(
            "The publication the entry cites for the association.",
            "The entry cites no publication.",
        ),
        meaning=Omitted,
    )
