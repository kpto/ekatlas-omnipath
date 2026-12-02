"""The proteins the abundance matrix names, one row each."""

from ekatlas import (
    Claim, Contract, Definition, DerivedRelation, DerivedRelationOptions,
    FieldDefinition, Limitation, Meaning, Omitted, Purpose, Selection, Shape,
    computed_field, value_expression,
)

from project.relation.derived.proteomemap_abundances.relation import (
    ProteomeMapAbundances,
)


measured = ProteomeMapAbundances.row_source()


class ProteomeMapMoleculeKey(Shape):
    symbol: Selection[str]
    namespace: Selection[str]


sides = measured.group_by(
    keys=ProteomeMapMoleculeKey,
    by=lambda row: {
        "symbol": value_expression("UNIPROT:").append(row.accession),
        "namespace": value_expression("UNIPROT"),
    },
)

molecule_key = sides.shape.by


class ProteomeMapMolecules(DerivedRelation(sides)):
    options = DerivedRelationOptions(
        name="proteomemap_molecules",
        contract=Contract(
            definition=Definition(
                grain="one row per protein the matrix names",
                identity=("symbol",),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the proteins the abundance matrix names, one row each, so a consumer can start from a molecule.",
                    limitations=(
                        Limitation("A protein appears once however many tissues the matrix measures it in."),
                    ),
                ),
                claims=(Claim("One row is one protein the matrix names."),),
            ),
        ),
    )

    symbol = computed_field(
        molecule_key.extract(lambda key: key.symbol),
        definition=FieldDefinition("The protein's accession with its system."),
        meaning=Omitted,
    )
    namespace = computed_field(
        molecule_key.extract(lambda key: key.namespace),
        definition=FieldDefinition("The accession system the key belongs to."),
        meaning=Omitted,
    )
