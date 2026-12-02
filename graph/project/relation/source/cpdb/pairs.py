"""The interaction rows, as the resource states them."""

from ekatlas import (
    Contract, Definition, Field, FieldDefinition, Limitation, Meaning, Omitted,
    Purpose, SourceRelation, SourceRelationOptions, field,
)

from project.asset.cpdb import Cpdb


def _text(value: str, absence: str) -> FieldDefinition:
    return FieldDefinition(value, null_meaning=absence)


class CpdbPairs(SourceRelation[Cpdb]):
    options = SourceRelationOptions(
        name="cpdb_pairs",
        contract=Contract(
            definition=Definition(
                grain="one row per interaction line the resource lists",
                identity=(
                    "interaction_participants_genename",
                    "interaction_publications",
                ),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the interaction lines the resource lists, one row per line, "
                    "with the packed gene-name list and the publications it states.",
                    limitations=(
                        Limitation(
                            "The participant columns are packed lists whose members "
                            "are rows of their own once split."
                        ),
                    ),
                ),
            ),
        ),
    )

    genenames: Field[str] = field(
        name="interaction_participants_genename",
        definition=_text(
            "The participants' gene names, packed as the resource states them.",
            "The line states no participant.",
        ),
        meaning=Omitted,
    )
    publications: Field[str] = field(
        name="interaction_publications",
        definition=_text(
            "The publications the resource lists for the interaction, packed.",
            "The line gives no reference.",
        ),
        meaning=Omitted,
    )
