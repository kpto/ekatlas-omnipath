"""The genes the variant classifications name, one row each."""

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

from project.relation.derived.clinvar_molecules._members import ClinVarGeneRows


member_rows = ClinVarGeneRows.row_source()


class ClinVarMoleculeKey(Shape):
    symbol: Selection[str]
    namespace: Selection[str]


molecules = member_rows.group_by(
    keys=ClinVarMoleculeKey,
    by=lambda row: {"symbol": row.symbol, "namespace": row.namespace},
)

molecule_key = molecules.shape.by


class ClinVarMolecules(DerivedRelation(molecules)):
    options = DerivedRelationOptions(
        name="clinvar_molecules",
        contract=Contract(
            definition=Definition(
                grain="one row per gene the variant classifications name",
                identity=("symbol",),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the genes the archive's classifications name, one row each, so "
                    "a consumer can start from a gene.",
                    limitations=(
                        Limitation(
                            "A gene appears once however many conditions its variants are "
                            "classified against."
                        ),
                    ),
                ),
                claims=(Claim("One row is one gene at least one pair names."),),
            ),
        ),
    )

    symbol = computed_field(
        molecule_key.extract(lambda key: key.symbol),
        definition=FieldDefinition("The gene's symbol with its system."),
        meaning=Omitted,
    )
    namespace = computed_field(
        molecule_key.extract(lambda key: key.namespace),
        definition=FieldDefinition("The naming system the gene's key belongs to."),
        meaning=Omitted,
    )
