"""The proteins the motif instances name, one row each."""

from ekatlas import (
    Claim, Contract, Definition, DerivedRelation, DerivedRelationOptions,
    FieldDefinition, Limitation, Meaning, Omitted, Purpose, Selection, Shape,
    computed_field,
)

from project.relation.derived.elm_molecules._members import ProteinRows


member_rows = ProteinRows.row_source()


class ElmMoleculeKey(Shape):
    symbol: Selection[str]
    namespace: Selection[str]


molecules = member_rows.group_by(
    keys=ElmMoleculeKey,
    by=lambda row: {"symbol": row.symbol, "namespace": row.namespace},
)

molecule_key = molecules.shape.by


class ElmMolecules(DerivedRelation(molecules)):
    options = DerivedRelationOptions(
        name="elm_molecules",
        contract=Contract(
            definition=Definition(grain="one row per protein the instances name", identity=("symbol",)),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the proteins the motif instances name, one row each.",
                    limitations=(Limitation("A protein appears once however many motifs it carries."),),
                ),
                claims=(Claim("One row is one protein at least one instance names."),),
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
