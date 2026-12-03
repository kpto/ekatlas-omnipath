"""The matrisome rows, as the workbook states them."""

from ekatlas import (
    Contract, Definition, Field, FieldDefinition, Limitation, Meaning, Omitted,
    Purpose, SourceRelation, SourceRelationOptions, field,
)

from project.asset.matrisome import Matrisome


def _text(value: str, absence: str) -> FieldDefinition:
    return FieldDefinition(value, null_meaning=absence)


class MatrisomeRows(SourceRelation[Matrisome]):
    options = SourceRelationOptions(
        name="matrisome_rows",
        contract=Contract(
            definition=Definition(
                grain="one row per matrisome gene",
                identity=("gene_symbol",),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the matrisome rows the resource states, one row per gene, "
                    "with the division and category it assigns.",
                    limitations=(
                        Limitation(
                            "A row is the resource's own assignment; it states no "
                            "evidence and no method."
                        ),
                    ),
                ),
            ),
        ),
    )

    division: Field[str] = field(
        definition=_text(
            "The top-level division the resource assigns.",
            "The row states no division.",
        ),
        meaning=Omitted,
    )
    category: Field[str] = field(
        definition=_text(
            "The category the resource assigns.",
            "The row states no category.",
        ),
        meaning=Omitted,
    )
    gene_symbol: Field[str] = field(
        name="gene_symbol",
        definition=_text(
            "The gene's symbol.",
            "The row states no symbol.",
        ),
        meaning=Omitted,
    )
    gene_name: Field[str] = field(
        name="gene_name",
        definition=_text(
            "The gene's name as the resource writes it.",
            "The row states no name.",
        ),
        meaning=Omitted,
    )
    uniprot_ids: Field[str] = field(
        name="uniprot_ids",
        definition=_text(
            "The accessions the resource lists, as it joins them.",
            "The row states no accession.",
        ),
        meaning=Omitted,
    )
