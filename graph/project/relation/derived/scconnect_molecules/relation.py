"""The genes the signalling pairs name, one row each."""

from typing import cast

from ekatlas import (
    Claim, Contract, Definition, DerivedRelation, DerivedRelationOptions,
    FieldDefinition, Limitation, Meaning, Omitted, Purpose, RowSource, Selection,
    Shape, computed_field,
)

from project.relation.derived.scconnect_molecules._members import LigandRows, TargetRows


sides = LigandRows.row_source().union(
    cast(RowSource[LigandRows], TargetRows.row_source())
)


class MoleculeKey(Shape):
    symbol: Selection[str]
    namespace: Selection[str]


molecules = sides.group_by(
    keys=MoleculeKey,
    by=lambda row: {"symbol": row.symbol, "namespace": row.namespace},
)

molecule_key = molecules.shape.by


class ScconnectMolecules(DerivedRelation(molecules)):
    options = DerivedRelationOptions(
        name="scconnect_molecules",
        contract=Contract(
            definition=Definition(grain="one row per molecule the rows name", identity=("symbol",)),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the molecules the rows name, one row each, so a consumer can start from one.",
                    limitations=(Limitation("A molecule appears once however many rows name it."),),
                ),
                claims=(Claim("One row is one molecule at least one row names."),),
            ),
        ),
    )

    symbol = computed_field(
        molecule_key.extract(lambda key: key.symbol),
        definition=FieldDefinition("The molecule's key with its system."),
        meaning=Omitted,
    )
    namespace = computed_field(
        molecule_key.extract(lambda key: key.namespace),
        definition=FieldDefinition("The identifier system the key belongs to."),
        meaning=Omitted,
    )
