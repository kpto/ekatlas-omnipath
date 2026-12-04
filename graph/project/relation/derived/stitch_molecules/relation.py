"""The proteins and chemicals the binding rows name, one row each."""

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
    RowSource,
    Selection,
    Shape,
    computed_field,
)

from project.relation.derived.stitch_molecules._members import (
    StitchChemicalSideRows,
    StitchProteinSideRows,
)


sides = StitchProteinSideRows.row_source().union(
    cast(RowSource[StitchProteinSideRows], StitchChemicalSideRows.row_source())
)


class StitchMoleculeKey(Shape):
    symbol: Selection[str]
    namespace: Selection[str]


molecules = sides.group_by(
    keys=StitchMoleculeKey,
    by=lambda row: {"symbol": row.symbol, "namespace": row.namespace},
)

molecule_key = molecules.shape.by


class StitchMolecules(DerivedRelation(molecules)):
    options = DerivedRelationOptions(
        name="stitch_molecules",
        contract=Contract(
            definition=Definition(
                grain="one row per protein or chemical the binding rows name",
                identity=("symbol",),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the proteins and chemicals the binding rows name, one row "
                    "each, so a consumer can start from a molecule.",
                    limitations=(
                        Limitation(
                            "A molecule appears once however many bindings name it."
                        ),
                    ),
                ),
                claims=(
                    Claim("One row is one molecule at least one binding names."),
                ),
            ),
        ),
    )

    symbol = computed_field(
        molecule_key.extract(lambda key: key.symbol),
        definition=FieldDefinition("The molecule's identifier with its system."),
        meaning=Omitted,
    )
    namespace = computed_field(
        molecule_key.extract(lambda key: key.namespace),
        definition=FieldDefinition("The identifier system the molecule belongs to."),
        meaning=Omitted,
    )
