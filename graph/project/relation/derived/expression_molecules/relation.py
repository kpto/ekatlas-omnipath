"""The genes the expression rows name, one row each."""

from ekatlas import (
    Claim, Contract, Definition, DerivedRelation, DerivedRelationOptions,
    FieldDefinition, Limitation, Meaning, Omitted, Purpose, Selection, Shape,
    computed_field,
)

from project.relation.derived.expression_molecules._members import ExpressionMemberRows


member_rows = ExpressionMemberRows.row_source()


class ExpressionMoleculeKey(Shape):
    symbol: Selection[str]
    namespace: Selection[str]


molecules = member_rows.group_by(
    keys=ExpressionMoleculeKey,
    by=lambda row: {"symbol": row.symbol, "namespace": row.namespace},
)

molecule_key = molecules.shape.by


class ExpressionMolecules(DerivedRelation(molecules)):
    options = DerivedRelationOptions(
        name="expression_molecules",
        contract=Contract(
            definition=Definition(
                grain="one row per gene the expression rows name",
                identity=("symbol",),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the genes the expression rows name, one row each, so a consumer can start from a molecule.",
                    limitations=(Limitation("A gene appears once however many tissues it is recorded in."),),
                ),
                claims=(Claim("One row is one gene at least one expression row names."),),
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
