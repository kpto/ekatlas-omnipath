"""The molecules the disease associations are about, one row each."""

from ekatlas import (
    Claim,
    Contract,
    Definition,
    DerivedRelation,
    DerivedRelationOptions,
    FieldDefinition,
    Limitation,
    Meaning,
    Omitted,
    Purpose,
    computed_field,
)

from project.relation.derived.annotation_molecules._genes import AnnotatedGeneRows


gene_rows = AnnotatedGeneRows.row_source()


class AnnotationMolecules(DerivedRelation(gene_rows)):
    options = DerivedRelationOptions(
        name="annotation_molecules",
        contract=Contract(
            definition=Definition(
                grain="one row per molecule an annotation is about",
                identity=("symbol",),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the molecules the disease associations are about, one row "
                    "each, so a consumer can start from a molecule.",
                    limitations=(
                        Limitation(
                            "The key is the gene's identifier with its system; the "
                            "same gene catalogued under another system is a second "
                            "molecule until an identity step resolves them."
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "One row is one molecule at least one annotation is about."
                    ),
                ),
            ),
        ),
    )

    symbol = computed_field(
        gene_rows.shape.symbol,
        definition=FieldDefinition(
            "The molecule's identifier with its system, as the source states it."
        ),
        meaning=Omitted,
    )
    namespace = computed_field(
        gene_rows.shape.namespace,
        definition=FieldDefinition(
            "The accession system the molecule's identifier belongs to."
        ),
        meaning=Omitted,
    )
