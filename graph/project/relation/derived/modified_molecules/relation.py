"""The molecules the modifications name, one row each."""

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

from project.relation.derived.modified_molecules._sides import (
    EnzymeSideRows,
    KeaEnzymeSideRows,
    KeaSubstrateSideRows,
    MimpEnzymeSideRows,
    MimpSubstrateSideRows,
    PhosphopointEnzymeSideRows,
    PhosphopointSubstrateSideRows,
    PhosnwEnzymeSideRows,
    PhosnwSubstrateSideRows,
    PhosphositeEnzymeSideRows,
    PhosphositeSubstrateSideRows,
    PhosphatomeEnzymeSideRows,
    PhosphatomeSubstrateSideRows,
    ProtmapperEnzymeSideRows,
    ProtmapperSubstrateSideRows,
    ProtmapperSymbolEnzymeSideRows,
    ProtmapperSymbolSubstrateSideRows,
    SubstrateSideRows,
)


class ModifiedMoleculeKey(Shape):
    symbol: Selection[str]
    namespace: Selection[str]


# The two side stages publish the same fields with the same types, so the union
# of their rows is well formed; the cast states that shared read contract.
sides = (
    EnzymeSideRows.row_source()
    .union(cast(RowSource[EnzymeSideRows], SubstrateSideRows.row_source()))
    .union(cast(RowSource[EnzymeSideRows], KeaEnzymeSideRows.row_source()))
    .union(cast(RowSource[EnzymeSideRows], KeaSubstrateSideRows.row_source()))
    .union(cast(RowSource[EnzymeSideRows], MimpEnzymeSideRows.row_source()))
    .union(cast(RowSource[EnzymeSideRows], MimpSubstrateSideRows.row_source()))
    .union(
        cast(RowSource[EnzymeSideRows], ProtmapperEnzymeSideRows.row_source())
    )
    .union(
        cast(RowSource[EnzymeSideRows], ProtmapperSubstrateSideRows.row_source())
    )
    .union(
        cast(RowSource[EnzymeSideRows], ProtmapperSymbolEnzymeSideRows.row_source())
    )
    .union(
        cast(
            RowSource[EnzymeSideRows],
            ProtmapperSymbolSubstrateSideRows.row_source(),
        )
    )
    .union(
        cast(RowSource[EnzymeSideRows], PhosphopointEnzymeSideRows.row_source())
    )
    .union(
        cast(RowSource[EnzymeSideRows], PhosphopointSubstrateSideRows.row_source())
    )
    .union(cast(RowSource[EnzymeSideRows], PhosnwEnzymeSideRows.row_source()))
    .union(cast(RowSource[EnzymeSideRows], PhosnwSubstrateSideRows.row_source()))
    .union(
        cast(RowSource[EnzymeSideRows], PhosphositeEnzymeSideRows.row_source())
    )
    .union(
        cast(RowSource[EnzymeSideRows], PhosphositeSubstrateSideRows.row_source())
    )
    .union(
        cast(RowSource[EnzymeSideRows], PhosphatomeEnzymeSideRows.row_source())
    )
    .union(
        cast(RowSource[EnzymeSideRows], PhosphatomeSubstrateSideRows.row_source())
    )
)

molecules = sides.group_by(
    keys=ModifiedMoleculeKey,
    by=lambda row: {"symbol": row.symbol, "namespace": row.namespace},
)

molecule_key = molecules.shape.by


class ModifiedMolecules(DerivedRelation(molecules)):
    options = DerivedRelationOptions(
        name="modified_molecules",
        contract=Contract(
            definition=Definition(
                grain="one row per molecule the modifications name",
                identity=("symbol",),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the enzymes and substrates the modifications name, one row "
                    "each, so a consumer can start from a molecule.",
                    limitations=(
                        Limitation(
                            "The key is the substrate's or enzyme's accession with "
                            "its system; an accession a second system spells "
                            "differently is a second molecule until an identity step "
                            "resolves them."
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "One row is one molecule named by at least one modification."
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
