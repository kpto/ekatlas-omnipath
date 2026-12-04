"""The proteins the structures name, one row each."""

from typing import cast

from ekatlas import (
    Claim, Contract, Definition, DerivedRelation, DerivedRelationOptions,
    FieldDefinition, Limitation, Meaning, Omitted, Purpose, RowSource, Selection,
    Shape, computed_field,
)

from project.relation.derived.structure_molecules._members import (
    StructureMemberRows,
    UniprotPdbMemberRows,
)


member_rows = StructureMemberRows.row_source().union(
    cast(RowSource[StructureMemberRows], UniprotPdbMemberRows.row_source())
)


class StructureMoleculeKey(Shape):
    symbol: Selection[str]
    namespace: Selection[str]


molecules = member_rows.group_by(
    keys=StructureMoleculeKey,
    by=lambda row: {"symbol": row.symbol, "namespace": row.namespace},
)

molecule_key = molecules.shape.by


class StructureMolecules(DerivedRelation(molecules)):
    options = DerivedRelationOptions(
        name="structure_molecules",
        contract=Contract(
            definition=Definition(
                grain="one row per protein at least one structure chain maps to",
                identity=("symbol",),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the proteins the structure table maps to, one row each, so a consumer can start from a molecule.",
                    limitations=(
                        Limitation("A protein appears once however many chains map to it."),
                    ),
                ),
                claims=(Claim("One row is one protein at least one structure chain maps to."),),
            ),
        ),
    )

    symbol = computed_field(
        molecule_key.extract(lambda key: key.symbol),
        definition=FieldDefinition("The protein's accession with its system."),
        meaning=Omitted,
    )
    namespace = computed_field(
        molecule_key.extract(lambda key: key.namespace),
        definition=FieldDefinition("The accession system the protein's key belongs to."),
        meaning=Omitted,
    )
