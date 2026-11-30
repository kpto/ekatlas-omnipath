"""The simple interaction format rows, as the file states them."""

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

from project.asset.pwcommons import PwCommons


class PwCommonsInteractions(SourceRelation[PwCommons]):
    options = SourceRelationOptions(
        name="pathway_commons_interactions",
        contract=Contract(
            definition=Definition(
                grain="one row per interacting pair and relation",
                identity=("interactor_a", "relation", "interactor_b"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the interacting pairs the file states, one row per pair and "
                    "relation.",
                    limitations=(
                        Limitation(
                            "A row states a pair and a relation name only; the file "
                            "carries no reference and no experimental system."
                        ),
                    ),
                ),
            ),
        ),
    )

    # The file states no header, so the three fields are fixed by position.
    interactor_a: Field[str] = field(
        definition=FieldDefinition(
            "The first gene's symbol, from the file's first column.",
            null_meaning="The source states no first gene.",
        ),
        meaning=Omitted,
    )
    relation: Field[str] = field(
        definition=FieldDefinition(
            "The relation name, from the file's second column.",
            null_meaning="The source states no relation.",
        ),
        meaning=Omitted,
    )
    interactor_b: Field[str] = field(
        definition=FieldDefinition(
            "The second gene's symbol, from the file's third column.",
            null_meaning="The source states no second gene.",
        ),
        meaning=Omitted,
    )
    source_file: Field[str] = field(
        definition=FieldDefinition(
            "The file the row came from, from the scan's own filename column.",
            null_meaning="The scan states no file.",
        ),
        meaning=Omitted,
    )
