"""The molecules the microRNA-target pairs name, one row each."""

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

from project.relation.derived.microrna_target_molecules._sides import (
    MicroRnaSideRows,
    Mir2DisGeneSideRows,
    Mir2DisRnaSideRows,
    MirecordsGeneSideRows,
    MirecordsRnaSideRows,
    NcRDeathGeneSideRows,
    NcRDeathRnaSideRows,
    TargetGeneSideRows,
)


class MicroRnaMoleculeKey(Shape):
    symbol: Selection[str]
    namespace: Selection[str]


# The two side stages publish the same fields with the same types, so the union
# of their rows is well formed; the cast states that shared read contract.
sides = (
    MicroRnaSideRows.row_source()
    .union(cast(RowSource[MicroRnaSideRows], TargetGeneSideRows.row_source()))
    .union(cast(RowSource[MicroRnaSideRows], NcRDeathRnaSideRows.row_source()))
    .union(cast(RowSource[MicroRnaSideRows], NcRDeathGeneSideRows.row_source()))
    .union(cast(RowSource[MicroRnaSideRows], Mir2DisRnaSideRows.row_source()))
    .union(cast(RowSource[MicroRnaSideRows], Mir2DisGeneSideRows.row_source()))
    .union(cast(RowSource[MicroRnaSideRows], MirecordsRnaSideRows.row_source()))
    .union(cast(RowSource[MicroRnaSideRows], MirecordsGeneSideRows.row_source()))
)

molecules = sides.group_by(
    keys=MicroRnaMoleculeKey,
    by=lambda row: {"symbol": row.symbol, "namespace": row.namespace},
)

molecule_key = molecules.shape.by


class MicroRnaTargetMolecules(DerivedRelation(molecules)):
    options = DerivedRelationOptions(
        name="microrna_target_molecules",
        contract=Contract(
            definition=Definition(
                grain="one row per molecule the microRNA-target pairs name",
                identity=("symbol",),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the microRNAs and target genes the pairs name, one row each, "
                    "so a consumer can start from either.",
                    limitations=(
                        Limitation(
                            "A microRNA is keyed by the name the source writes in its "
                            "own system, because the source states no accession the "
                            "graph reads; a target gene is keyed by its symbol in the "
                            "HGNC system."
                        ),
                    ),
                ),
                claims=(
                    Claim("One row is one molecule named by at least one pair."),
                ),
            ),
        ),
    )

    symbol = computed_field(
        molecule_key.extract(lambda key: key.symbol),
        definition=FieldDefinition(
            "The microRNA's name or the gene's symbol, with its system."
        ),
        meaning=Omitted,
    )
    namespace = computed_field(
        molecule_key.extract(lambda key: key.namespace),
        definition=FieldDefinition(
            "The naming system the molecule's key belongs to."
        ),
        meaning=Omitted,
    )
