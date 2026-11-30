"""The gene and condition pairs with the condition resolved onto its term."""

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
    value_expression,
)

from project.relation.derived.clinvar_pairs.relation import ClinVarPairs
from project.relation.source.mondo.terms import MondoTerms


pairs = ClinVarPairs.row_source()

joined = pairs.join(
    MondoTerms.row_source(),
    on=lambda pair, term: (pair.mondo_id, term.term_id),
    how="inner",
)


class ClinVarGeneConditions(DerivedRelation(joined)):
    options = DerivedRelationOptions(
        name="clinvar_gene_conditions",
        contract=Contract(
            definition=Definition(
                grain="one row per gene and condition whose identifier the vocabulary publishes",
                identity=("gene_symbol", "mondo_id"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the gene and condition pairs with the condition resolved onto "
                    "the vocabulary's term, so the identifier a record carries can be "
                    "read.",
                    limitations=(
                        Limitation(
                            "A pair whose condition identifier the vocabulary does not "
                            "publish is absent rather than guessed."
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "One row is one gene and one condition the archive states and the "
                        "vocabulary defines."
                    ),
                ),
            ),
        ),
    )

    gene_symbol = computed_field(
        joined.shape.left.extract(lambda pair: pair.gene_symbol),
        definition=FieldDefinition("The gene's symbol as the archive writes it."),
        meaning=Omitted,
    )
    mondo_id = computed_field(
        joined.shape.left.extract(lambda pair: pair.mondo_id),
        definition=FieldDefinition("The condition identifier."),
        meaning=Omitted,
    )
    condition_name = computed_field(
        joined.shape.right.extract(lambda term: term.term_name),
        definition=FieldDefinition("The condition's name as the vocabulary states it."),
        meaning=Omitted,
    )
