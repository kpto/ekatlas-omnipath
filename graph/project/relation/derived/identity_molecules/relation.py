"""The molecules the identity links name, one row each."""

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

from project.relation.derived.identity_molecules._sides import (
    CanonicalKeyRows,
    SourceKeyRows,
)


class IdentityMoleculeKey(Shape):
    symbol: Selection[str]
    namespace: Selection[str]


# The two side stages publish the same fields with the same types, so the union
# of their rows is well formed; the cast states that shared read contract.
sides = SourceKeyRows.row_source().union(
    cast(RowSource[SourceKeyRows], CanonicalKeyRows.row_source())
)

molecules = sides.group_by(
    keys=IdentityMoleculeKey,
    by=lambda row: {"symbol": row.symbol, "namespace": row.namespace},
)

molecule_key = molecules.shape.by


class IdentityMolecules(DerivedRelation(molecules)):
    options = DerivedRelationOptions(
        name="identity_molecules",
        contract=Contract(
            definition=Definition(
                grain="one row per molecule the identity links name",
                identity=("symbol",),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the molecules the identity links name, one row each, so both "
                    "a source key and its canonical key exist as molecules a consumer "
                    "can reach and follow.",
                    limitations=(
                        Limitation(
                            "Most of these molecules exist only because the authority "
                            "cross-references them; they carry no relation of their "
                            "own, so a consumer must read the identity edge before "
                            "treating one as carrying prior knowledge."
                        ),
                    ),
                ),
                claims=(
                    Claim("One row is one molecule named by at least one link."),
                ),
            ),
        ),
    )

    symbol = computed_field(
        molecule_key.extract(lambda key: key.symbol),
        definition=FieldDefinition(
            "The molecule's key, with the system its spelling states."
        ),
        meaning=Omitted,
    )
    namespace = computed_field(
        molecule_key.extract(lambda key: key.namespace),
        definition=FieldDefinition(
            "The identifier system the molecule's key belongs to."
        ),
        meaning=Omitted,
    )
