"""The genes the phenotype annotations name, one row each."""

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

from project.relation.derived.hpo_molecules._members import HpoGeneRows


member_rows = HpoGeneRows.row_source()


class HpoMoleculeKey(Shape):
    symbol: Selection[str]
    namespace: Selection[str]


molecules = member_rows.group_by(
    keys=HpoMoleculeKey,
    by=lambda row: {"symbol": row.symbol, "namespace": row.namespace},
)

molecule_key = molecules.shape.by


class HpoMolecules(DerivedRelation(molecules)):
    options = DerivedRelationOptions(
        name="hpo_molecules",
        contract=Contract(
            definition=Definition(
                grain="one row per gene the phenotype annotations name",
                identity=("symbol",),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the genes the phenotype annotations name, one row each, so a "
                    "consumer can start from a gene.",
                    limitations=(
                        Limitation(
                            "A gene appears once however many phenotypes it is recorded "
                            "with."
                        ),
                    ),
                ),
                claims=(Claim("One row is one gene at least one annotation names."),),
            ),
        ),
    )

    symbol = computed_field(
        molecule_key.extract(lambda key: key.symbol),
        definition=FieldDefinition("The gene's identifier with its system."),
        meaning=Omitted,
    )
    namespace = computed_field(
        molecule_key.extract(lambda key: key.namespace),
        definition=FieldDefinition("The identifier system the gene's key belongs to."),
        meaning=Omitted,
    )
