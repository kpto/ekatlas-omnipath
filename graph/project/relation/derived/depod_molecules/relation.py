"""The molecules the phosphatase-substrate rows name, one row each."""

from typing import cast

from ekatlas import (
    Claim, Contract, Definition, DerivedRelation, DerivedRelationOptions,
    FieldDefinition, Limitation, Meaning, Omitted, Purpose, RowSource, Selection,
    Shape, computed_field,
)

from project.relation.derived.depod_molecules._members import EnzymeRows, SubstrateRows


sides = EnzymeRows.row_source().union(
    cast(RowSource[EnzymeRows], SubstrateRows.row_source())
)


class DepodMoleculeKey(Shape):
    symbol: Selection[str]
    namespace: Selection[str]


molecules = sides.group_by(
    keys=DepodMoleculeKey,
    by=lambda row: {"symbol": row.symbol, "namespace": row.namespace},
)

molecule_key = molecules.shape.by


class DepodMolecules(DerivedRelation(molecules)):
    options = DerivedRelationOptions(
        name="depod_molecules",
        contract=Contract(
            definition=Definition(grain="one row per participant the rows name", identity=("symbol",)),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the participants the rows name, one row each, keyed in the "
                    "resource's own system because its names are not all standard symbols.",
                    limitations=(Limitation("A name appears once however many pairs it takes part in."),),
                ),
                claims=(Claim("One row is one participant at least one pair names."),),
            ),
        ),
    )

    symbol = computed_field(
        molecule_key.extract(lambda key: key.symbol),
        definition=FieldDefinition("The participant's key with its system."),
        meaning=Omitted,
    )
    namespace = computed_field(
        molecule_key.extract(lambda key: key.namespace),
        definition=FieldDefinition("The identifier system the key belongs to."),
        meaning=Omitted,
    )
