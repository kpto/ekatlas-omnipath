"""The endocrine-gene rows, as the atlas states them."""

from ekatlas import (
    Contract, Definition, Field, FieldDefinition, Limitation, Meaning, Omitted,
    Purpose, SourceRelation, SourceRelationOptions, field,
)

from project.asset.hormone2cell import Hormone2cell


def _text(value: str, absence: str) -> FieldDefinition:
    return FieldDefinition(value, null_meaning=absence)


class Hormone2cellRows(SourceRelation[Hormone2cell]):
    options = SourceRelationOptions(
        name="hormone2cell_rows",
        contract=Contract(
            definition=Definition(
                grain="one row per gene the atlas classifies",
                identity=("gene",),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the genes the atlas classifies, one row per gene with its "
                    "category, its identifier and whether the atlas includes it.",
                    limitations=(
                        Limitation(
                            "The sheet states a title and a blank row above the field "
                            "header; the declared skip names the field header."
                        ),
                    ),
                ),
            ),
        ),
    )

    gene: Field[str] = field(
        definition=_text(
            "The gene's symbol.",
            "The row states no symbol.",
        ),
        meaning=Omitted,
    )
    category: Field[str] = field(
        definition=_text(
            "The category the atlas states.",
            "The row states no category.",
        ),
        meaning=Omitted,
    )
    id: Field[str] = field(
        definition=_text(
            "The identifier the atlas states for the gene.",
            "The row states no identifier.",
        ),
        meaning=Omitted,
    )
    status_in_h2c: Field[str] = field(
        name="status_in_h2c",
        definition=_text(
            "Whether the atlas includes the gene.",
            "The row states no status.",
        ),
        meaning=Omitted,
    )
