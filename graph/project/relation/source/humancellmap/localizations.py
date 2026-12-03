"""The prey rows, as the resource states them."""

from ekatlas import (
    Contract, Definition, Field, FieldDefinition, Limitation, Meaning, Omitted,
    Purpose, SourceRelation, SourceRelationOptions, field,
)

from project.asset.humancellmap import HumanCellMap


def _text(value: str, absence: str) -> FieldDefinition:
    return FieldDefinition(value, null_meaning=absence)


class HumanCellMapRows(SourceRelation[HumanCellMap]):
    options = SourceRelationOptions(
        name="humancellmap_rows",
        contract=Contract(
            definition=Definition(
                grain="one row per prey protein",
                identity=("symbol", "uniprot"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the prey rows the resource states, one row per protein, with "
                    "the localization it predicts and the identifiers it writes.",
                    limitations=(
                        Limitation(
                            "A row is the resource's own prediction; it states no "
                            "condition, cell type or confidence."
                        ),
                    ),
                ),
            ),
        ),
    )

    symbol: Field[str] = field(
        definition=_text(
            "The protein's gene symbol.",
            "The row states no symbol.",
        ),
        meaning=Omitted,
    )
    mmf_localization: Field[str] = field(
        name="mmf_localization",
        definition=_text(
            "The localization the resource predicts, as its own name.",
            "The row states no localization.",
        ),
        meaning=Omitted,
    )
    safe_localization: Field[str] = field(
        name="safe_localization",
        definition=_text(
            "The localization a second method predicts, as its own name.",
            "The row states no second localization.",
        ),
        meaning=Omitted,
    )
    uniprot: Field[str] = field(
        definition=_text(
            "The protein's accession.",
            "The row states no accession.",
        ),
        meaning=Omitted,
    )
