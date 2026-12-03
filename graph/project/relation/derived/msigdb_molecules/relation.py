"""The genes the gene sets list, one row each."""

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

from project.relation.derived.msigdb_members.relation import MsigdbMembers


members = MsigdbMembers.row_source()


class MsigdbMoleculeKey(Shape):
    symbol: Selection[str]
    namespace: Selection[str]


sides = members.group_by(
    keys=MsigdbMoleculeKey,
    by=lambda row: {
        "symbol": value_expression("HGNC:").append(row.member),
        "namespace": value_expression("HGNC"),
    },
)

molecule_key = sides.shape.by


class MsigdbMolecules(DerivedRelation(sides)):
    options = DerivedRelationOptions(
        name="msigdb_molecules",
        contract=Contract(
            definition=Definition(
                grain="one row per gene a gene set lists",
                identity=("symbol",),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the genes the gene sets list, one row each, so a consumer can "
                    "start from a molecule.",
                    limitations=(
                        Limitation(
                            "A gene appears once however many sets list it."
                        ),
                    ),
                ),
                claims=(
                    Claim("One row is one gene at least one set lists."),
                ),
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
        definition=FieldDefinition(
            "The accession system the molecule's symbol belongs to."
        ),
        meaning=Omitted,
    )
