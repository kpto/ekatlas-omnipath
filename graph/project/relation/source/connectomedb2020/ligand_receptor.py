"""The ligand-receptor pair rows, as the file states them."""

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

from project.asset.connectomedb2020 import ConnectomeDb2020


def _text(value: str, absence: str) -> FieldDefinition:
    return FieldDefinition(value, null_meaning=absence)


class ConnectomeDbPairs(SourceRelation[ConnectomeDb2020]):
    options = SourceRelationOptions(
        name="ligand_receptor",
        contract=Contract(
            definition=Definition(
                grain="one row per ligand and receptor the source records together",
                identity=("ligand_gene_symbol", "receptor_gene_symbol"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the ligand-receptor pairs the resource records, one row per "
                    "ligand and receptor.",
                    limitations=(
                        Limitation(
                            "A row is the resource's own pairing; it states no "
                            "direction, no effect and no cell type."
                        ),
                    ),
                ),
            ),
        ),
    )

    ligand_gene_symbol: Field[str] = field(
        definition=_text(
            "The ligand's gene symbol as the source writes it.",
            "The source states no ligand for the row.",
        ),
        meaning=Omitted,
    )
    receptor_gene_symbol: Field[str] = field(
        definition=_text(
            "The receptor's gene symbol as the source writes it.",
            "The source states no receptor for the row.",
        ),
        meaning=Omitted,
    )
    ligand_location: Field[str] = field(
        definition=_text(
            "The location the source records for the ligand, where it records one.",
            "The source records no location.",
        ),
        meaning=Omitted,
    )
