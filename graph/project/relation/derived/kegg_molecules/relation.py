"""The proteins the KEGG pathway lists, one row each."""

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
    value_expression,
)

from project.relation.derived.kegg_members.relation import KeggMembers


members = KeggMembers.row_source()


class KeggMoleculeKey(Shape):
    symbol: Selection[str]
    namespace: Selection[str]


sides = members.group_by(
    keys=KeggMoleculeKey,
    by=lambda row: {
        "symbol": value_expression("UNIPROT:").append(row.member),
        "namespace": value_expression("UNIPROT"),
    },
)

molecule_key = sides.shape.by


class KeggMolecules(DerivedRelation(sides)):
    options = DerivedRelationOptions(
        name="kegg_molecules",
        contract=Contract(
            definition=Definition(
                grain="one row per protein a KEGG pathway lists",
                identity=("symbol",),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the proteins the KEGG pathways list, one row each, so a "
                    "consumer can start from a molecule.",
                    limitations=(
                        Limitation(
                            "A protein appears once however many pathways list it."
                        ),
                    ),
                ),
                claims=(
                    Claim("One row is one protein at least one pathway lists."),
                ),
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
