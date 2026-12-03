"""The ligand-receptor rows, as the resource states them."""

from ekatlas import (
    Contract, Definition, Field, FieldDefinition, Limitation, Meaning, Omitted,
    Purpose, SourceRelation, SourceRelationOptions, field,
)

from project.asset.connectomedb import ConnectomeDb


def _text(value: str, absence: str) -> FieldDefinition:
    return FieldDefinition(value, null_meaning=absence)


class ConnectomedbRows(SourceRelation[ConnectomeDb]):
    options = SourceRelationOptions(
        name="connectomedb_rows",
        contract=Contract(
            definition=Definition(
                grain="one row per interaction the resource states",
                identity=("interaction_id",),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the interaction rows the resource states, one row per "
                    "interaction, with the human symbols and locations it writes.",
                    limitations=(
                        Limitation(
                            "A symbol cell states the symbol and its aliases; the graph "
                            "keeps the cell as written and resolves the symbol in a "
                            "relation."
                        ),
                    ),
                ),
            ),
        ),
    )

    interaction_id: Field[str] = field(
        name="interaction_id",
        definition=_text(
            "The resource's identifier for the interaction.",
            "The row states no identifier.",
        ),
        meaning=Omitted,
    )
    human_ligand_symbols: Field[str] = field(
        name="human_ligand_symbols",
        definition=_text(
            "The human ligand's symbol cell as the resource writes it.",
            "The row states no human ligand.",
        ),
        meaning=Omitted,
    )
    human_receptor_symbols: Field[str] = field(
        name="human_receptor_symbols",
        definition=_text(
            "The human receptor's symbol cell as the resource writes it.",
            "The row states no human receptor.",
        ),
        meaning=Omitted,
    )
    ligand_location: Field[str] = field(
        name="ligand_location",
        definition=_text(
            "The location the resource places the ligand in.",
            "The row states no ligand location.",
        ),
        meaning=Omitted,
    )
    receptor_location: Field[str] = field(
        name="receptor_location",
        definition=_text(
            "The location the resource places the receptor in.",
            "The row states no receptor location.",
        ),
        meaning=Omitted,
    )
