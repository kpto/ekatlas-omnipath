"""The gene identifier and symbol rows, as the file states them."""

from ekatlas import (
    Contract, Definition, Field, FieldDefinition, Limitation, Meaning, Omitted,
    Purpose, SourceRelation, SourceRelationOptions, field,
)

from project.asset.ensembl import Ensembl


def _text(value: str, absence: str) -> FieldDefinition:
    return FieldDefinition(value, null_meaning=absence)


class EnsemblGeneRows(SourceRelation[Ensembl]):
    options = SourceRelationOptions(
        name="ensembl_genes",
        contract=Contract(
            definition=Definition(
                grain="one row per gene",
                identity=("ensembl_gene",),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the identifier and the symbol the genome system states, one "
                    "row per gene.",
                    limitations=(
                        Limitation(
                            "The file states exactly two fields, so a row carries no "
                            "other claim about the gene."
                        ),
                    ),
                ),
            ),
        ),
    )

    # The file states no header, so the two fields are fixed by position.
    ensembl_gene: Field[str] = field(
        definition=_text(
            "The gene's genome-system identifier, from the first column.",
            "The row states none.",
        ),
        meaning=Omitted,
    )
    gene_symbol: Field[str] = field(
        definition=_text(
            "The gene's symbol, from the second column.",
            "The row states no symbol.",
        ),
        meaning=Omitted,
    )
