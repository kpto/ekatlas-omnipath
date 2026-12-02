"""The proteins the pathway membership places, one row each."""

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

from project.relation.derived.reactome_members.relation import ReactomeMembers


members = ReactomeMembers.row_source()


class ReactomeMoleculeKey(Shape):
    symbol: Selection[str]
    namespace: Selection[str]


sides = members.group_by(
    keys=ReactomeMoleculeKey,
    by=lambda row: {
        "symbol": value_expression("UNIPROT:").append(row.member),
        "namespace": value_expression("UNIPROT"),
    },
)

molecule_key = sides.shape.by


class ReactomeMolecules(DerivedRelation(sides)):
    options = DerivedRelationOptions(
        name="reactome_molecules",
        contract=Contract(
            definition=Definition(
                grain="one row per protein a pathway lists",
                identity=("symbol",),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the proteins the pathways place, one row each, so a consumer "
                    "can start from a molecule.",
                    limitations=(
                        Limitation(
                            "A protein appears once however many pathways list it."
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "One row is one protein at least one pathway lists."
                    ),
                ),
            ),
        ),
    )

    symbol = computed_field(
        molecule_key.extract(lambda key: key.symbol),
        definition=FieldDefinition(
            "The molecule's accession with its accession system."
        ),
        meaning=Omitted,
    )
    namespace = computed_field(
        molecule_key.extract(lambda key: key.namespace),
        definition=FieldDefinition("The accession system the accession belongs to."),
        meaning=Omitted,
    )
