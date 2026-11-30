"""The accession and gene identifier rows, as the authority states them."""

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

from project.asset.uniprot_gene_ids import UniprotGeneIds


def _text(value: str, absence: str) -> FieldDefinition:
    return FieldDefinition(value, null_meaning=absence)


class GeneIdRows(SourceRelation[UniprotGeneIds]):
    options = SourceRelationOptions(
        name="gene_ids",
        contract=Contract(
            definition=Definition(
                grain="one row per accession and gene identifier",
                identity=("accession", "gene_id"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the gene identifiers the authority maps to human protein accessions.",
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

    # The file states no header, so the fields are fixed by position.
    accession: Field[str] = field(
        definition=_text(
            "The protein accession the row is about.",
            "The row states no accession.",
        ),
        meaning=Omitted,
    )
    id_type: Field[str] = field(
        definition=_text(
            "The identifier system the row states.",
            "The row states no identifier system.",
        ),
        meaning=Omitted,
    )
    gene_id: Field[str] = field(
        definition=_text(
            "The gene identifier the row states.",
            "The row states no gene identifier.",
        ),
        meaning=Omitted,
    )
