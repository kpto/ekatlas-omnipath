"""The predicted complexes and their genes, one molecule each."""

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
from ekatlas.distribution.languages.data import RowSource

from project.relation.derived.compleat_molecules._sides import (
    CompleatComplexSideRows,
    CompleatMemberSideRows,
)


class CompleatMoleculeKey(Shape):
    symbol: Selection[str]
    namespace: Selection[str]


# The two side stages publish the same fields with the same types, so the union
# of their rows is well formed; the cast states that shared read contract.
sides = CompleatComplexSideRows.row_source().union(
    cast(
        RowSource[CompleatComplexSideRows],
        CompleatMemberSideRows.row_source(),
    )
)

molecules = sides.group_by(
    keys=CompleatMoleculeKey,
    by=lambda row: {"symbol": row.symbol, "namespace": row.namespace},
)

molecule_key = molecules.shape.by


class CompleatMolecules(DerivedRelation(molecules)):
    options = DerivedRelationOptions(
        name="compleat_molecules",
        contract=Contract(
            definition=Definition(
                grain="one row per molecule the predicted complexes name",
                identity=("symbol",),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the predicted complexes and their listed genes as molecules, "
                    "one row each, so a consumer can start from a complex or a gene.",
                    limitations=(
                        Limitation(
                            "A complex is keyed by the resource's own identifier; a gene "
                            "is keyed by its identifier, so a gene named under two "
                            "systems appears twice."
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "One row is a complex or a gene named by at least one membership "
                        "row."
                    ),
                ),
            ),
        ),
    )

    symbol = computed_field(
        molecule_key.extract(lambda key: key.symbol),
        definition=FieldDefinition(
            "The complex identifier or the gene identifier with its system."
        ),
        meaning=Omitted,
    )
    namespace = computed_field(
        molecule_key.extract(lambda key: key.namespace),
        definition=FieldDefinition(
            "The accession system the molecule's key belongs to."
        ),
        meaning=Omitted,
    )
