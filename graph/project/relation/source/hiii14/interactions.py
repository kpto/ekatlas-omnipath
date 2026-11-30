"""The screened pair rows, as the workbook states them."""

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

from project.asset.hiii14 import Hiii14


def _text(value: str, absence: str) -> FieldDefinition:
    return FieldDefinition(value, null_meaning=absence)


class Hiii14Interactions(SourceRelation[Hiii14]):
    options = SourceRelationOptions(
        name="screened_pairs",
        contract=Contract(
            definition=Definition(
                grain="one row per protein pair the screen reports",
                identity=("entrez_gene_ida", "entrez_gene_idb"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the protein pairs the screen reports, one row per pair.",
                    limitations=(
                        Limitation(
                            "A row is the screen's own result, not an independent "
                            "confirmation of the pair."
                        ),
                    ),
                ),
            ),
        ),
    )

    entrez_gene_ida: Field[str] = field(
        definition=_text(
            "The first participant's gene identifier.",
            "The row states no identifier for the first participant.",
        ),
        meaning=Omitted,
    )
    entrez_gene_idb: Field[str] = field(
        definition=_text(
            "The second participant's gene identifier.",
            "The row states no identifier for the second participant.",
        ),
        meaning=Omitted,
    )
    gene_symbol_a: Field[str] = field(
        definition=_text(
            "The first participant's gene symbol.",
            "The row states no symbol for the first participant.",
        ),
        meaning=Omitted,
    )
    gene_symbol_b: Field[str] = field(
        definition=_text(
            "The second participant's gene symbol.",
            "The row states no symbol for the second participant.",
        ),
        meaning=Omitted,
    )
    screens_found: Field[str] = field(
        definition=_text(
            "The number of screens that found the pair.",
            "The row states no screen count.",
        ),
        meaning=Omitted,
    )
