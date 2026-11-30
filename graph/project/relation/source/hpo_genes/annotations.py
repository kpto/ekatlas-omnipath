"""The gene-to-phenotype rows, as the file states them."""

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

from project.asset.hpo_genes import HpoGenes


def _text(value: str, absence: str) -> FieldDefinition:
    return FieldDefinition(value, null_meaning=absence)


class HpoAnnotations(SourceRelation[HpoGenes]):
    options = SourceRelationOptions(
        name="hpo_annotations",
        contract=Contract(
            definition=Definition(
                grain="one row per gene, phenotype and disease context",
                identity=("ncbi_gene_id", "hpo_id", "disease_id"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the phenotypes recorded for a gene, one row per gene, "
                    "phenotype and disease context.",
                    limitations=(
                        Limitation(
                            "A row is an association assembled from annotations, not an "
                            "observation of a patient."
                        ),
                    ),
                ),
            ),
        ),
    )

    ncbi_gene_id: Field[str] = field(
        definition=_text(
            "The gene's identifier.",
            "The row states no gene identifier.",
        ),
        meaning=Omitted,
    )
    gene_symbol: Field[str] = field(
        definition=_text(
            "The gene's symbol.",
            "The row states no gene symbol.",
        ),
        meaning=Omitted,
    )
    hpo_id: Field[str] = field(
        definition=_text(
            "The phenotype's identifier in the vocabulary.",
            "The row states no phenotype identifier.",
        ),
        meaning=Omitted,
    )
    hpo_name: Field[str] = field(
        definition=_text(
            "The phenotype's name as the file writes it.",
            "The row states no phenotype name.",
        ),
        meaning=Omitted,
    )
    frequency: Field[str] = field(
        definition=_text(
            "The frequency the row states, as words or a range.",
            "The row states no frequency.",
        ),
        meaning=Omitted,
    )
    disease_id: Field[str] = field(
        definition=_text(
            "The disease context the row states.",
            "The row states no disease context.",
        ),
        meaning=Omitted,
    )
