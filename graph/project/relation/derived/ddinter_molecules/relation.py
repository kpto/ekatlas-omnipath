"""The drugs the interaction rows name, one row each."""

from typing import cast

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
from ekatlas import RowSource

from project.relation.derived.ddinter_molecules._members import (
    FirstDrugRows,
    SecondDrugRows,
)


sides = FirstDrugRows.row_source().union(
    cast(RowSource[FirstDrugRows], SecondDrugRows.row_source())
)


class DdinterMoleculeKey(Shape):
    symbol: Selection[str]
    namespace: Selection[str]


molecules = sides.group_by(
    keys=DdinterMoleculeKey,
    by=lambda row: {"symbol": row.symbol, "namespace": row.namespace},
)

molecule_key = molecules.shape.by


class DdinterMolecules(DerivedRelation(molecules)):
    options = DerivedRelationOptions(
        name="ddinter_molecules",
        contract=Contract(
            definition=Definition(
                grain="one row per drug the interaction rows name",
                identity=("symbol",),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the drugs the interaction rows name, one row each, so a "
                    "consumer can start from a drug.",
                    limitations=(
                        Limitation(
                            "A drug appears once however many interactions it is recorded "
                            "with; the resource's own identifier is the key, because the "
                            "rows state no other system."
                        ),
                    ),
                ),
                claims=(Claim("One row is one drug at least one interaction names."),),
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
