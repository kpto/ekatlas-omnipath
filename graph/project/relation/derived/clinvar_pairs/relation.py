"""The gene and condition identifiers the variant rows state, one row each."""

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
    Selection,
    Shape,
    computed_field,
)

from project.relation.derived.clinvar_pairs._members import ClinVarPairRows


rows = ClinVarPairRows.row_source()


class ClinVarPairKey(Shape):
    gene_symbol: Selection[str]
    mondo_id: Selection[str]


pairs = rows.group_by(
    keys=ClinVarPairKey,
    by=lambda row: {"gene_symbol": row.gene_symbol, "mondo_id": row.mondo_id},
)

pair_key = pairs.shape.by


class ClinVarPairs(DerivedRelation(pairs)):
    options = DerivedRelationOptions(
        name="clinvar_pairs",
        contract=Contract(
            definition=Definition(
                grain="one row per gene and condition identifier the variant rows state",
                identity=("gene_symbol", "mondo_id"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the gene and condition identifier pairs the archive's variant "
                    "classifications state, one row each, so a consumer can start from a "
                    "gene.",
                    limitations=(
                        Limitation(
                            "A pair appears once however many variants state it; the "
                            "variant's own classification is not carried."
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "One row is one gene and one condition identifier the archive "
                        "states together."
                    ),
                ),
            ),
        ),
    )

    gene_symbol = computed_field(
        pair_key.extract(lambda key: key.gene_symbol),
        definition=FieldDefinition("The gene's symbol as the archive writes it."),
        meaning=Omitted,
    )
    mondo_id = computed_field(
        pair_key.extract(lambda key: key.mondo_id),
        definition=FieldDefinition("The condition identifier the archive states."),
        meaning=Omitted,
    )
