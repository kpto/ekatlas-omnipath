"""The cell-type marker rows, as the resource states them."""

from ekatlas import (
    Contract, Definition, Field, FieldDefinition, Limitation, Meaning, Omitted,
    Purpose, SourceRelation, SourceRelationOptions, field,
)

from project.asset.panglaodb import Panglaodb


def _text(value: str, absence: str) -> FieldDefinition:
    return FieldDefinition(value, null_meaning=absence)


class PanglaodbRows(SourceRelation[Panglaodb]):
    options = SourceRelationOptions(
        name="panglaodb_rows",
        contract=Contract(
            definition=Definition(
                grain="one row per gene and cell type the resource marks",
                identity=("official_gene_symbol", "cell_type"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the marker rows the resource states, one row per gene and cell "
                    "type, by the columns the file names.",
                    limitations=(
                        Limitation(
                            "A gene may mark several cell types; the row states one."
                        ),
                    ),
                ),
            ),
        ),
    )

    species: Field[str] = field(
        definition=_text(
            "The organisms the row is stated for, which the row predicate names.",
            "The row states no organism.",
        ),
        meaning=Omitted,
    )
    official_gene_symbol: Field[str] = field(
        name="official_gene_symbol",
        definition=_text("The gene's symbol.", "The row states none."),
        meaning=Omitted,
    )
    cell_type: Field[str] = field(
        name="cell_type",
        definition=_text(
            "The cell type the gene marks.",
            "The row states no cell type.",
        ),
        meaning=Omitted,
    )
    organ: Field[str] = field(
        definition=_text("The organ the resource states.", "The row states none."),
        meaning=Omitted,
    )
    germ_layer: Field[str] = field(
        name="germ_layer",
        definition=_text("The germ layer the resource states.", "The row states none."),
        meaning=Omitted,
    )
