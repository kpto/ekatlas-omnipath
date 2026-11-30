"""The accession and gene name rows, as the authority states them."""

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

from project.asset.uniprot_gene_names import UniprotGeneNames


def _text(value: str, absence: str) -> FieldDefinition:
    return FieldDefinition(value, null_meaning=absence)


class GeneNameRows(SourceRelation[UniprotGeneNames]):
    options = SourceRelationOptions(
        name="gene_names",
        contract=Contract(
            definition=Definition(
                grain="one row per accession and gene name",
                identity=("accession", "gene_name"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the gene names the authority maps to human protein accessions.",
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
    gene_name: Field[str] = field(
        definition=_text(
            "The gene name the row states.",
            "The row states no gene name.",
        ),
        meaning=Omitted,
    )
