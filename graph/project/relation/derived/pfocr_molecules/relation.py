"""The genes the pathway figures list, one row each."""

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

from project.relation.derived.pfocr_members.relation import PfocrMembers


members = PfocrMembers.row_source()


class PfocrMoleculeKey(Shape):
    symbol: Selection[str]
    namespace: Selection[str]


sides = members.group_by(
    keys=PfocrMoleculeKey,
    by=lambda row: {
        "symbol": value_expression("ENTREZ:").append(row.member),
        "namespace": value_expression("ENTREZ"),
    },
)

molecule_key = sides.shape.by


class PfocrMolecules(DerivedRelation(sides)):
    options = DerivedRelationOptions(
        name="pfocr_molecules",
        contract=Contract(
            definition=Definition(
                grain="one row per gene a pathway figure lists",
                identity=("symbol",),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the genes the pathway figures list, one row each, so a "
                    "consumer can start from a molecule.",
                    limitations=(
                        Limitation(
                            "A gene appears once however many figures list it."
                        ),
                    ),
                ),
                claims=(
                    Claim("One row is one gene at least one figure lists."),
                ),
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
        definition=FieldDefinition(
            "The accession system the molecule's identifier belongs to."
        ),
        meaning=Omitted,
    )
