"""The gene cross-reference rows, as the authority states them."""

from ekatlas import (
    Contract, Definition, Field, FieldDefinition, Limitation, Meaning, Omitted,
    Purpose, SourceRelation, SourceRelationOptions, field,
)

from project.asset.gene2ensembl import Gene2Ensembl


def _text(value: str, absence: str) -> FieldDefinition:
    return FieldDefinition(value, null_meaning=absence)


class Gene2EnsemblMapping(SourceRelation[Gene2Ensembl]):
    options = SourceRelationOptions(
        name="gene2ensembl_mapping",
        contract=Contract(
            definition=Definition(
                grain="one row per gene identifier and the genome-system identifier",
                identity=("geneid", "ensembl_gene_identifier"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the authority's cross-reference rows, one row per gene "
                    "identifier, with the genome-system identifier it maps to.",
                    limitations=(
                        Limitation(
                            "A row states the authority's own mapping; the graph reads "
                            "the pair and no confidence.",
                        ),
                    ),
                ),
            ),
        ),
    )

    tax_id: Field[str] = field(
        name="tax_id",
        definition=_text(
            "The organism the row is stated for, which the row predicate names.",
            "The row states no organism.",
        ),
        meaning=Omitted,
    )
    geneid: Field[str] = field(
        definition=_text(
            "The gene identifier.",
            "The row states no identifier.",
        ),
        meaning=Omitted,
    )
    ensembl_gene_identifier: Field[str] = field(
        name="ensembl_gene_identifier",
        definition=_text(
            "The genome-system identifier it maps to.",
            "The row states no genome-system identifier.",
        ),
        meaning=Omitted,
    )
