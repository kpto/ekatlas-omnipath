"""The component rows, as the file states them."""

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

from project.asset.adhesome_components import AdhesomeComponents


def _text(value: str, absence: str) -> FieldDefinition:
    return FieldDefinition(value, null_meaning=absence)


class AdhesomeComponentRows(SourceRelation[AdhesomeComponents]):
    options = SourceRelationOptions(
        name="adhesome_components",
        contract=Contract(
            definition=Definition(
                grain="one row per protein the resource catalogues",
                identity=("official_symbol",),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the proteins the resource catalogues, one row per protein "
                    "with the identifiers and category it states.",
                    limitations=(
                        Limitation(
                            "A row states a spelling for the symbol; the graph does "
                            "not check it against any nomenclature."
                        ),
                    ),
                ),
            ),
        ),
    )

    official_symbol: Field[str] = field(
        definition=_text(
            "The protein's gene symbol as the resource writes it.",
            "The row states no symbol.",
        ),
        meaning=Omitted,
    )
    gene_id: Field[str] = field(
        definition=_text(
            "The protein's gene identifier.",
            "The row states no gene identifier.",
        ),
        meaning=Omitted,
    )
    swiss_prot_id: Field[str] = field(
        definition=_text(
            "The protein's accession.",
            "The row states no accession.",
        ),
        meaning=Omitted,
    )
    functional_category: Field[str] = field(
        definition=_text(
            "The functional category the resource places the protein in, in its own "
            "words.",
            "The row states no category.",
        ),
        meaning=Omitted,
    )
