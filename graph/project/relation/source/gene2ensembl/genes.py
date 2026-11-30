"""The gene to protein rows, as the table states them."""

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

from project.asset.gene2ensembl import Gene2Ensembl


def _text(value: str, absence: str) -> FieldDefinition:
    return FieldDefinition(value, null_meaning=absence)


class GeneRecords(SourceRelation[Gene2Ensembl]):
    options = SourceRelationOptions(
        name="gene_records",
        contract=Contract(
            definition=Definition(
                grain="one row per gene and transcript record",
                identity=("geneid", "ensembl_protein_identifier"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the human gene and Ensembl records the table relates, one row "
                    "per gene and transcript.",
                    limitations=(
                        Limitation(
                            "A row is a cross-reference the authority publishes, not an "
                            "observation."
                        ),
                    ),
                ),
            ),
        ),
    )

    tax_id: Field[str] = field(
        definition=_text(
            "The taxon the row states.",
            "The row states no taxon.",
        ),
        meaning=Omitted,
    )
    geneid: Field[str] = field(
        definition=_text(
            "The gene identifier the row states.",
            "The row states no gene identifier.",
        ),
        meaning=Omitted,
    )
    ensembl_protein_identifier: Field[str] = field(
        definition=_text(
            "The Ensembl protein identifier the row states.",
            "The row states no Ensembl protein identifier.",
        ),
        meaning=Omitted,
    )
