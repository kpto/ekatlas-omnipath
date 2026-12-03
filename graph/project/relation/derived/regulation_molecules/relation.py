"""The molecules the regulations name, one row each."""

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

from project.relation.derived.regulation_molecules._sides import (
    AdhesomeRegulatedSideRows,
    CollecTri2RegulatedSideRows,
    CollecTri2RegulatingSideRows,
    DorotheaRegulatedSideRows,
    DorotheaRegulatingSideRows,
    DorotheaGitRegulatedSideRows,
    DorotheaGitRegulatingSideRows,
    EncodeRegulatedSideRows,
    EncodeRegulatingSideRows,
    Ca1RegulatedSideRows,
    Ca1RegulatingSideRows,
    PazarFactorSideRows,
    PazarTargetSideRows,
    AdhesomeRegulatingSideRows,
    RegulatedSideRows,
    RegulatingSideRows,
    TransmirRegulatedSideRows,
    TransmirRegulatingSideRows,
    TrrustRegulatedSideRows,
    TrrustRegulatingSideRows,
    WangRegulatedSideRows,
    WangRegulatingSideRows,
)


class MoleculeKey(Shape):
    symbol: Selection[str]
    namespace: Selection[str]


# The side stages publish the same fields with the same types, so the union of
# their rows is well formed; the cast states that shared read contract.
sides = (
    RegulatingSideRows.row_source()
    .union(cast(RowSource[RegulatingSideRows], RegulatedSideRows.row_source()))
    .union(
        cast(
            RowSource[RegulatingSideRows],
            TrrustRegulatingSideRows.row_source(),
        )
    )
    .union(
        cast(RowSource[RegulatingSideRows], TrrustRegulatedSideRows.row_source())
    )
    .union(
        cast(
            RowSource[RegulatingSideRows],
            TransmirRegulatingSideRows.row_source(),
        )
    )
    .union(
        cast(
            RowSource[RegulatingSideRows],
            TransmirRegulatedSideRows.row_source(),
        )
    )
    .union(
        cast(
            RowSource[RegulatingSideRows],
            AdhesomeRegulatingSideRows.row_source(),
        )
    )
    .union(
        cast(
            RowSource[RegulatingSideRows],
            AdhesomeRegulatedSideRows.row_source(),
        )
    )
    .union(
        cast(
            RowSource[RegulatingSideRows],
            PazarFactorSideRows.row_source(),
        )
    )
    .union(
        cast(
            RowSource[RegulatingSideRows],
            PazarTargetSideRows.row_source(),
        )
    )
    .union(
        cast(
            RowSource[RegulatingSideRows],
            DorotheaRegulatingSideRows.row_source(),
        )
    )
    .union(
        cast(
            RowSource[RegulatingSideRows],
            DorotheaRegulatedSideRows.row_source(),
        )
    )
    .union(
        cast(
            RowSource[RegulatingSideRows],
            CollecTri2RegulatingSideRows.row_source(),
        )
    )
    .union(
        cast(
            RowSource[RegulatingSideRows],
            CollecTri2RegulatedSideRows.row_source(),
        )
    )
    .union(
        cast(
            RowSource[RegulatingSideRows],
            DorotheaGitRegulatingSideRows.row_source(),
        )
    )
    .union(
        cast(
            RowSource[RegulatingSideRows],
            DorotheaGitRegulatedSideRows.row_source(),
        )
    )
    .union(
        cast(
            RowSource[RegulatingSideRows],
            WangRegulatingSideRows.row_source(),
        )
    )
    .union(
        cast(
            RowSource[RegulatingSideRows],
            WangRegulatedSideRows.row_source(),
        )
    )
    .union(
        cast(
            RowSource[RegulatingSideRows],
            EncodeRegulatingSideRows.row_source(),
        )
    )
    .union(
        cast(
            RowSource[RegulatingSideRows],
            EncodeRegulatedSideRows.row_source(),
        )
    )
    .union(
        cast(
            RowSource[RegulatingSideRows],
            Ca1RegulatingSideRows.row_source(),
        )
    )
    .union(
        cast(
            RowSource[RegulatingSideRows],
            Ca1RegulatedSideRows.row_source(),
        )
    )
)

molecules = sides.group_by(
    keys=MoleculeKey,
    by=lambda row: {"symbol": row.symbol, "namespace": row.namespace},
)

molecule_key = molecules.shape.by


class RegulationMolecules(DerivedRelation(molecules)):
    options = DerivedRelationOptions(
        name="regulation_molecules",
        contract=Contract(
            definition=Definition(
                grain="one row per molecule the regulations name",
                identity=("symbol",),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the molecules the regulations name, one row each, so a "
                    "consumer can start from a molecule.",
                    limitations=(
                        Limitation(
                            "A molecule appears once however many regulations name "
                            "it; two genes a source spells the same collapse to one "
                            "row."
                        ),
                        Limitation(
                            "A regulation the source writes without a molecule symbol "
                            "contributes no molecule here."
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "One row is one molecule named by at least one regulation."
                    ),
                ),
            ),
        ),
    )

    symbol = computed_field(
        molecule_key.extract(lambda key: key.symbol),
        definition=FieldDefinition(
            "The molecule's gene symbol as the source writes it."
        ),
        meaning=Omitted,
    )
    namespace = computed_field(
        molecule_key.extract(lambda key: key.namespace),
        definition=FieldDefinition(
            "The accession system the molecule's symbol belongs to."
        ),
        meaning=Omitted,
    )
