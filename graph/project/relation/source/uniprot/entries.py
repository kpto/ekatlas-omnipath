"""The entry rows, as the knowledgebase states them."""

from ekatlas import (
    Contract, Definition, Field, FieldDefinition, Limitation, Meaning, Omitted,
    Purpose, SourceRelation, SourceRelationOptions, field,
)

from project.asset.uniprot import Uniprot


def _text(value: str, absence: str) -> FieldDefinition:
    return FieldDefinition(value, null_meaning=absence)


class UniprotEntryRows(SourceRelation[Uniprot]):
    options = SourceRelationOptions(
        name="uniprot_entry_rows",
        contract=Contract(
            definition=Definition(
                grain="one row per entry the knowledgebase states",
                identity=("entry",),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the entries the knowledgebase states, one row per entry with "
                    "its accession, organism and enzyme class.",
                    limitations=(
                        Limitation(
                            "The knowledgebase states many annotations per entry; the "
                            "graph reads the accession, the organism and the enzyme "
                            "class."
                        ),
                    ),
                ),
            ),
        ),
    )

    entry: Field[str] = field(
        definition=_text(
            "The entry's accession.",
            "The row states no accession.",
        ),
        meaning=Omitted,
    )
    organism_id: Field[str] = field(
        definition=_text(
            "The organism's taxonomy identifier.",
            "The row states no organism.",
        ),
        meaning=Omitted,
    )
    ec_number: Field[str] = field(
        definition=_text(
            "The enzyme class the knowledgebase states.",
            "The row states no enzyme class.",
        ),
        meaning=Omitted,
    )
