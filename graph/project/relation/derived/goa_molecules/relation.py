"""The proteins the annotations name, one row each."""

from ekatlas import (
    Claim, Contract, Definition, DerivedRelation, DerivedRelationOptions,
    FieldDefinition, Limitation, Meaning, Omitted, Purpose, Selection, Shape,
    computed_field,
)

from project.relation.derived.goa_molecules._members import GoaProteinRows


member_rows = GoaProteinRows.row_source()


class GoaMoleculeKey(Shape):
    symbol: Selection[str]
    namespace: Selection[str]


molecules = member_rows.group_by(
    keys=GoaMoleculeKey,
    by=lambda row: {"symbol": row.symbol, "namespace": row.namespace},
)

molecule_key = molecules.shape.by


class GoaMolecules(DerivedRelation(molecules)):
    options = DerivedRelationOptions(
        name="goa_molecules",
        contract=Contract(
            definition=Definition(grain="one row per protein the annotations name", identity=("symbol",)),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the proteins the annotations name, one row each, so a consumer "
                    "can start from a protein.",
                    limitations=(Limitation("A protein appears once however many terms it is annotated with."),),
                ),
                claims=(Claim("One row is one protein at least one annotation names."),),
            ),
        ),
    )

    symbol = computed_field(
        molecule_key.extract(lambda key: key.symbol),
        definition=FieldDefinition("The protein's key with its system."),
        meaning=Omitted,
    )
    namespace = computed_field(
        molecule_key.extract(lambda key: key.namespace),
        definition=FieldDefinition("The identifier system the key belongs to."),
        meaning=Omitted,
    )
