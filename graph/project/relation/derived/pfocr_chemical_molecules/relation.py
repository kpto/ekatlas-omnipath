"""The chemicals the pathway figures list, one row each."""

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

from project.relation.derived.pfocr_chemical_members.relation import (
    PfocrChemicalMembers,
)


members = PfocrChemicalMembers.row_source()


class PfocrChemicalMoleculeKey(Shape):
    symbol: Selection[str]
    namespace: Selection[str]


sides = members.group_by(
    keys=PfocrChemicalMoleculeKey,
    by=lambda row: {
        "symbol": row.member,
        "namespace": value_expression("CHEBI"),
    },
)

molecule_key = sides.shape.by


class PfocrChemicalMolecules(DerivedRelation(sides)):
    options = DerivedRelationOptions(
        name="pfocr_chemical_molecules",
        contract=Contract(
            definition=Definition(
                grain="one row per chemical a pathway figure lists",
                identity=("symbol",),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the chemicals the pathway figures list, one row each, so a "
                    "consumer can start from a molecule.",
                    limitations=(
                        Limitation(
                            "A chemical appears once however many figures list it."
                        ),
                    ),
                ),
                claims=(
                    Claim("One row is one chemical at least one figure lists."),
                ),
            ),
        ),
    )

    symbol = computed_field(
        molecule_key.extract(lambda key: key.symbol),
        definition=FieldDefinition("The chemical's identifier with its system."),
        meaning=Omitted,
    )
    namespace = computed_field(
        molecule_key.extract(lambda key: key.namespace),
        definition=FieldDefinition(
            "The accession system the molecule's identifier belongs to."
        ),
        meaning=Omitted,
    )
