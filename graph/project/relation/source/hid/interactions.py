"""The literature-derived interaction rows, as the file states them."""

from ekatlas import (
    Contract, Definition, Field, FieldDefinition, Limitation, Meaning, Omitted,
    Purpose, SourceRelation, SourceRelationOptions, field,
)

from project.asset.hid import Hid


class HidInteractions(SourceRelation[Hid]):
    options = SourceRelationOptions(
        name="literature_interactions",
        contract=Contract(
            definition=Definition(
                grain="one row per pair of genes",
                identity=("gene_a", "gene_b"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the gene pairs the resource states, one row per pair.",
                    limitations=(
                        Limitation("A row states the pair only; it carries no reference and no method."),
                    ),
                ),
            ),
        ),
    )

    # The file states no header, so the two fields are fixed by position.
    gene_a: Field[str] = field(
        definition=FieldDefinition(
            "The first gene's Ensembl identifier, from the first column.",
            null_meaning="The row states no first gene.",
        ),
        meaning=Omitted,
    )
    gene_b: Field[str] = field(
        definition=FieldDefinition(
            "The second gene's Ensembl identifier, from the second column.",
            null_meaning="The row states no second gene.",
        ),
        meaning=Omitted,
    )
