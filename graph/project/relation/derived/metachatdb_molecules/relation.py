"""The metabolites and sensors the rows name, one row each."""

from typing import cast

from ekatlas import (
    Claim, Contract, Definition, DerivedRelation, DerivedRelationOptions,
    FieldDefinition, Limitation, Meaning, Omitted, Purpose, RowSource, Selection,
    Shape, computed_field,
)

from project.relation.derived.metachatdb_molecules._members import (
    MetaboliteRows,
    SensorRows,
)


sides = MetaboliteRows.row_source().union(
    cast(RowSource[MetaboliteRows], SensorRows.row_source())
)


class MetachatdbMoleculeKey(Shape):
    symbol: Selection[str]
    namespace: Selection[str]


molecules = sides.group_by(
    keys=MetachatdbMoleculeKey,
    by=lambda row: {"symbol": row.symbol, "namespace": row.namespace},
)

molecule_key = molecules.shape.by


class MetachatdbMolecules(DerivedRelation(molecules)):
    options = DerivedRelationOptions(
        name="metachatdb_molecules",
        contract=Contract(
            definition=Definition(grain="one row per molecule the rows name", identity=("symbol",)),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the metabolites and sensors the rows name, one row each, so a "
                    "consumer can start from either.",
                    limitations=(Limitation("A molecule appears once however many pairs name it."),),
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
