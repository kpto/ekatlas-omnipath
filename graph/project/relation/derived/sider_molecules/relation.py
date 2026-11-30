"""The drugs the side-effect rows name, one row each."""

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

from project.relation.derived.sider_molecules._members import SiderDrugRows


member_rows = SiderDrugRows.row_source()


class SiderMoleculeKey(Shape):
    symbol: Selection[str]
    namespace: Selection[str]


molecules = member_rows.group_by(
    keys=SiderMoleculeKey,
    by=lambda row: {"symbol": row.symbol, "namespace": row.namespace},
)

molecule_key = molecules.shape.by


class SiderMolecules(DerivedRelation(molecules)):
    options = DerivedRelationOptions(
        name="sider_molecules",
        contract=Contract(
            definition=Definition(
                grain="one row per drug the side-effect rows name",
                identity=("symbol",),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the drugs the side-effect rows name, one row each, so a "
                    "consumer can start from a drug.",
                    limitations=(
                        Limitation(
                            "A drug appears once however many side effects it is "
                            "recorded with."
                        ),
                    ),
                ),
                claims=(Claim("One row is one drug at least one side-effect row names."),),
            ),
        ),
    )

    symbol = computed_field(
        molecule_key.extract(lambda key: key.symbol),
        definition=FieldDefinition("The drug's identifier with its system."),
        meaning=Omitted,
    )
    namespace = computed_field(
        molecule_key.extract(lambda key: key.namespace),
        definition=FieldDefinition("The identifier system the drug's key belongs to."),
        meaning=Omitted,
    )
