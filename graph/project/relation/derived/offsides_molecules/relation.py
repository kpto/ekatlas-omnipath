"""The drugs the reported pairs name, one row each."""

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

from project.relation.derived.offsides_molecules._members import OffsidesDrugRows


member_rows = OffsidesDrugRows.row_source()


class OffsidesMoleculeKey(Shape):
    symbol: Selection[str]
    namespace: Selection[str]


molecules = member_rows.group_by(
    keys=OffsidesMoleculeKey,
    by=lambda row: {"symbol": row.symbol, "namespace": row.namespace},
)

molecule_key = molecules.shape.by


class OffsidesMolecules(DerivedRelation(molecules)):
    options = DerivedRelationOptions(
        name="offsides_molecules",
        contract=Contract(
            definition=Definition(
                grain="one row per drug the reported pairs name",
                identity=("symbol",),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the drugs the reported pairs name, one row each, so a consumer "
                    "can start from a drug.",
                    limitations=(
                        Limitation(
                            "A drug appears once however many events it is reported with; "
                            "the resource's own identifier is the key, because the rows "
                            "state no other system."
                        ),
                    ),
                ),
                claims=(Claim("One row is one drug at least one pair names."),),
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
