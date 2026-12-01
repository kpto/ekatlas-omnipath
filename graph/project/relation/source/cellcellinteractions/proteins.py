"""The protein and role rows, as the file states them."""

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

from project.asset.cellcellinteractions import CellCellInteractions


def _text(value: str, absence: str) -> FieldDefinition:
    return FieldDefinition(value, null_meaning=absence)


class CellCellProteins(SourceRelation[CellCellInteractions]):
    options = SourceRelationOptions(
        name="cellcell_proteins",
        contract=Contract(
            definition=Definition(
                grain="one row per protein the resource lists",
                identity=("hgnc_symbol",),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the proteins the resource lists and the role flag it states "
                    "for each, one row per protein.",
                    limitations=(
                        Limitation(
                            "The flag is one composite string; the row keeps it as the "
                            "resource writes it."
                        ),
                    ),
                ),
            ),
        ),
    )

    hgnc_symbol: Field[str] = field(
        definition=_text(
            "The protein's gene symbol.",
            "The row states no symbol.",
        ),
        meaning=Omitted,
    )
    curated_protein_type: Field[str] = field(
        definition=_text(
            "The role flag the resource states for the protein.",
            "The row states no role.",
        ),
        meaning=Omitted,
    )
