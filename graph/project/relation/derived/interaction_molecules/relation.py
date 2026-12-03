"""The molecules the binary interactions name, one row each."""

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

from project.relation.derived.interaction_molecules._sides import (
    AcsnFirstInteractorRows,
    AcsnSecondInteractorRows,
    AdhesomeFirstInteractorRows,
    AdhesomeSecondInteractorRows,
    AlzpathwayFirstInteractorRows,
    AlzpathwaySecondInteractorRows,
    ArnFirstInteractorRows,
    ArnSecondInteractorRows,
    CcmapFirstInteractorRows,
    CcmapSecondInteractorRows,
    DeathFirstInteractorRows,
    DeathSecondInteractorRows,
    WojtowiczFirstInteractorRows,
    WojtowiczSecondInteractorRows,
    CpdbFirstInteractorRows,
    CpdbSecondInteractorRows,
    ExchangeFirstInteractorRows,
    ExchangeSecondInteractorRows,
    FirstInteractorRows,
    InwebFirstInteractorRows,
    InwebSecondInteractorRows,
    LmpidFirstInteractorRows,
    LmpidSecondInteractorRows,
    MppiFirstInteractorRows,
    MppiSecondInteractorRows,
    MrclinksdbMetaboliteRows,
    MrclinksdbProteinRows,
    MacrophageFirstInteractorRows,
    MacrophageSecondInteractorRows,
    NetPathFirstInteractorRows,
    NetPathSecondInteractorRows,
    PmidbMetaboliteRows,
    PmidbProteinRows,
    SecondInteractorRows,
    SwitchesElmFirstInteractorRows,
    SwitchesElmSecondInteractorRows,
)


class InteractionMoleculeKey(Shape):
    symbol: Selection[str]
    namespace: Selection[str]


# The side stages publish the same fields with the same types, so their rows
# stack; the casts state that shared read contract.
sides = (
    FirstInteractorRows.row_source()
    .union(cast(RowSource[FirstInteractorRows], SecondInteractorRows.row_source()))
    .union(
        cast(
            RowSource[FirstInteractorRows],
            ExchangeFirstInteractorRows.row_source(),
        )
    )
    .union(
        cast(
            RowSource[FirstInteractorRows],
            ExchangeSecondInteractorRows.row_source(),
        )
    )
    .union(
        cast(
            RowSource[FirstInteractorRows],
            AdhesomeFirstInteractorRows.row_source(),
        )
    )
    .union(
        cast(
            RowSource[FirstInteractorRows],
            AdhesomeSecondInteractorRows.row_source(),
        )
    )
    .union(
        cast(
            RowSource[FirstInteractorRows],
            NetPathFirstInteractorRows.row_source(),
        )
    )
    .union(
        cast(
            RowSource[FirstInteractorRows],
            NetPathSecondInteractorRows.row_source(),
        )
    )
    .union(
        cast(
            RowSource[FirstInteractorRows],
            CpdbFirstInteractorRows.row_source(),
        )
    )
    .union(
        cast(
            RowSource[FirstInteractorRows],
            CpdbSecondInteractorRows.row_source(),
        )
    )
    .union(
        cast(
            RowSource[FirstInteractorRows],
            MppiFirstInteractorRows.row_source(),
        )
    )
    .union(
        cast(
            RowSource[FirstInteractorRows],
            MppiSecondInteractorRows.row_source(),
        )
    )
    .union(
        cast(
            RowSource[FirstInteractorRows],
            LmpidFirstInteractorRows.row_source(),
        )
    )
    .union(
        cast(
            RowSource[FirstInteractorRows],
            LmpidSecondInteractorRows.row_source(),
        )
    )
    .union(
        cast(
            RowSource[FirstInteractorRows],
            AcsnFirstInteractorRows.row_source(),
        )
    )
    .union(
        cast(
            RowSource[FirstInteractorRows],
            AcsnSecondInteractorRows.row_source(),
        )
    )
    .union(
        cast(
            RowSource[FirstInteractorRows],
            InwebFirstInteractorRows.row_source(),
        )
    )
    .union(
        cast(
            RowSource[FirstInteractorRows],
            InwebSecondInteractorRows.row_source(),
        )
    )
    .union(
        cast(
            RowSource[FirstInteractorRows],
            MrclinksdbMetaboliteRows.row_source(),
        )
    )
    .union(
        cast(
            RowSource[FirstInteractorRows],
            MrclinksdbProteinRows.row_source(),
        )
    )
    .union(
        cast(
            RowSource[FirstInteractorRows],
            AlzpathwayFirstInteractorRows.row_source(),
        )
    )
    .union(
        cast(
            RowSource[FirstInteractorRows],
            AlzpathwaySecondInteractorRows.row_source(),
        )
    )
    .union(
        cast(
            RowSource[FirstInteractorRows],
            ArnFirstInteractorRows.row_source(),
        )
    )
    .union(
        cast(
            RowSource[FirstInteractorRows],
            ArnSecondInteractorRows.row_source(),
        )
    )
    .union(
        cast(
            RowSource[FirstInteractorRows],
            MacrophageFirstInteractorRows.row_source(),
        )
    )
    .union(
        cast(
            RowSource[FirstInteractorRows],
            MacrophageSecondInteractorRows.row_source(),
        )
    )
    .union(
        cast(
            RowSource[FirstInteractorRows],
            CcmapFirstInteractorRows.row_source(),
        )
    )
    .union(
        cast(
            RowSource[FirstInteractorRows],
            CcmapSecondInteractorRows.row_source(),
        )
    )
    .union(
        cast(
            RowSource[FirstInteractorRows],
            WojtowiczFirstInteractorRows.row_source(),
        )
    )
    .union(
        cast(
            RowSource[FirstInteractorRows],
            WojtowiczSecondInteractorRows.row_source(),
        )
    )
    .union(
        cast(
            RowSource[FirstInteractorRows],
            DeathFirstInteractorRows.row_source(),
        )
    )
    .union(
        cast(
            RowSource[FirstInteractorRows],
            DeathSecondInteractorRows.row_source(),
        )
    )
    .union(
        cast(
            RowSource[FirstInteractorRows],
            SwitchesElmFirstInteractorRows.row_source(),
        )
    )
    .union(
        cast(
            RowSource[FirstInteractorRows],
            SwitchesElmSecondInteractorRows.row_source(),
        )
    )
    .union(
        cast(
            RowSource[FirstInteractorRows],
            PmidbMetaboliteRows.row_source(),
        )
    )
    .union(
        cast(
            RowSource[FirstInteractorRows],
            PmidbProteinRows.row_source(),
        )
    )
)

molecules = sides.group_by(
    keys=InteractionMoleculeKey,
    by=lambda row: {"symbol": row.symbol, "namespace": row.namespace},
)

molecule_key = molecules.shape.by


class InteractionMolecules(DerivedRelation(molecules)):
    options = DerivedRelationOptions(
        name="interaction_molecules",
        contract=Contract(
            definition=Definition(
                grain="one row per molecule the binary interactions name",
                identity=("symbol",),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the molecules the binary interactions name, one row each, so "
                    "a consumer can start from a molecule.",
                    limitations=(
                        Limitation(
                            "The key is the gene identifier with its system; a "
                            "molecule the source states without an identifier "
                            "contributes no row."
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "One row is one molecule named by at least one interaction."
                    ),
                ),
            ),
        ),
    )

    symbol = computed_field(
        molecule_key.extract(lambda key: key.symbol),
        definition=FieldDefinition(
            "The molecule's identifier with its system, as the source states it."
        ),
        meaning=Omitted,
    )
    namespace = computed_field(
        molecule_key.extract(lambda key: key.namespace),
        definition=FieldDefinition(
            "The accession system the molecule's identifier belongs to."
        ),
        meaning=Omitted,
    )
