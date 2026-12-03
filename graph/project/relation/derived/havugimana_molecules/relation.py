"""The predicted complexes and their subunits, one molecule each."""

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

from project.relation.derived.havugimana_molecules._sides import (
    HavugimanaComplexSideRows,
    HavugimanaMemberSideRows,
)


class HavugimanaMoleculeKey(Shape):
    symbol: Selection[str]
    namespace: Selection[str]


# The two side stages publish the same fields with the same types, so the union
# of their rows is well formed; the cast states that shared read contract.
sides = HavugimanaComplexSideRows.row_source().union(
    cast(
        RowSource[HavugimanaComplexSideRows],
        HavugimanaMemberSideRows.row_source(),
    )
)

molecules = sides.group_by(
    keys=HavugimanaMoleculeKey,
    by=lambda row: {"symbol": row.symbol, "namespace": row.namespace},
)

molecule_key = molecules.shape.by


class HavugimanaMolecules(DerivedRelation(molecules)):
    options = DerivedRelationOptions(
        name="havugimana_molecules",
        contract=Contract(
            definition=Definition(
                grain="one row per molecule the predicted complexes name",
                identity=("symbol",),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the predicted complexes and their listed subunits as "
                    "molecules, one row each, so a consumer can start from a complex or "
                    "a subunit.",
                    limitations=(
                        Limitation(
                            "A complex is keyed by the resource's own identifier; a "
                            "subunit is keyed by its accession, so a subunit named "
                            "under two systems appears twice."
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "One row is a complex or a subunit named by at least one "
                        "membership row."
                    ),
                ),
            ),
        ),
    )

    symbol = computed_field(
        molecule_key.extract(lambda key: key.symbol),
        definition=FieldDefinition(
            "The complex identifier or the subunit accession with its system."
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
