"""The molecules the causal actions name, one row each."""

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

from project.relation.derived.action_molecules._sides import (
    ActedOnSideRows,
    ActingSideRows,
)


class ActionMoleculeKey(Shape):
    symbol: Selection[str]
    namespace: Selection[str]


# The two side stages publish the same fields with the same types, so the union
# of their rows is well formed; the cast states that shared read contract.
sides = ActingSideRows.row_source().union(
    cast(RowSource[ActingSideRows], ActedOnSideRows.row_source())
)

molecules = sides.group_by(
    keys=ActionMoleculeKey,
    by=lambda row: {"symbol": row.symbol, "namespace": row.namespace},
)

molecule_key = molecules.shape.by


class ActionMolecules(DerivedRelation(molecules)):
    options = DerivedRelationOptions(
        name="action_molecules",
        contract=Contract(
            definition=Definition(
                grain="one row per molecule the causal actions name",
                identity=("symbol",),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the molecules the causal actions name, one row each, so a "
                    "consumer can start from a molecule.",
                    limitations=(
                        Limitation(
                            "The key is the accession the row states together with "
                            "its system; the same molecule catalogued under two "
                            "systems appears twice."
                        ),
                        Limitation(
                            "An action the source writes without an accession "
                            "contributes no molecule here."
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "One row is one molecule named by at least one causal action."
                    ),
                ),
            ),
        ),
    )

    symbol = computed_field(
        molecule_key.extract(lambda key: key.symbol),
        definition=FieldDefinition(
            "The molecule's accession with its accession system, as the source "
            "states them."
        ),
        meaning=Omitted,
    )
    namespace = computed_field(
        molecule_key.extract(lambda key: key.namespace),
        definition=FieldDefinition(
            "The accession system the molecule's accession belongs to."
        ),
        meaning=Omitted,
    )
