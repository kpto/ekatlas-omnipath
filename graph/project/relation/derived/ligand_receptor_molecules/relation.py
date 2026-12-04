"""The molecules the ligand-receptor pairs name, one row each."""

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

from project.relation.derived.ligand_receptor_molecules._sides import (
    CellcallLigandRows,
    CellChatLigandRows,
    CellChatReceptorRows,
    NeuronChatLigandRows,
    NeuronChatReceptorRows,
    ConnectomedbLigandRows,
    ConnectomedbReceptorRows,
    RamiLigandRows,
    RamiReceptorRows,
    BaccinLigandRows,
    BaccinReceptorRows,
    CellTalkLigandRows,
    CellTalkReceptorRows,
    ItalkLigandRows,
    ItalkReceptorRows,
    CellcallReceptorRows,
    CellinkerLigandRows,
    CellinkerReceptorRows,
    LaterLigandRows,
    LaterReceptorRows,
    LrdbLigandRows,
    LrdbReceptorRows,
    LigandSideRows,
    ReceptorSideRows,
    TalklrLigandRows,
    TalklrReceptorRows,
    WorkbookLigandRows,
    WorkbookReceptorRows,
    IcellnetLigandRows,
    IcellnetReceptorRows,
)


class LigandReceptorMoleculeKey(Shape):
    symbol: Selection[str]
    namespace: Selection[str]


# The two side stages publish the same fields with the same types, so the union
# of their rows is well formed; the cast states that shared read contract.
sides = (
    LigandSideRows.row_source()
    .union(cast(RowSource[LigandSideRows], ReceptorSideRows.row_source()))
    .union(cast(RowSource[LigandSideRows], WorkbookLigandRows.row_source()))
    .union(cast(RowSource[LigandSideRows], WorkbookReceptorRows.row_source()))
    .union(cast(RowSource[LigandSideRows], TalklrLigandRows.row_source()))
    .union(cast(RowSource[LigandSideRows], TalklrReceptorRows.row_source()))
    .union(cast(RowSource[LigandSideRows], LrdbLigandRows.row_source()))
    .union(cast(RowSource[LigandSideRows], LrdbReceptorRows.row_source()))
    .union(cast(RowSource[LigandSideRows], CellinkerLigandRows.row_source()))
    .union(cast(RowSource[LigandSideRows], CellinkerReceptorRows.row_source()))
    .union(cast(RowSource[LigandSideRows], LaterLigandRows.row_source()))
    .union(cast(RowSource[LigandSideRows], LaterReceptorRows.row_source()))
    .union(cast(RowSource[LigandSideRows], CellcallLigandRows.row_source()))
    .union(cast(RowSource[LigandSideRows], CellcallReceptorRows.row_source()))
    .union(cast(RowSource[LigandSideRows], CellTalkLigandRows.row_source()))
    .union(cast(RowSource[LigandSideRows], CellTalkReceptorRows.row_source()))
    .union(cast(RowSource[LigandSideRows], ItalkLigandRows.row_source()))
    .union(cast(RowSource[LigandSideRows], ItalkReceptorRows.row_source()))
    .union(cast(RowSource[LigandSideRows], CellChatLigandRows.row_source()))
    .union(cast(RowSource[LigandSideRows], CellChatReceptorRows.row_source()))
    .union(cast(RowSource[LigandSideRows], NeuronChatLigandRows.row_source()))
    .union(cast(RowSource[LigandSideRows], NeuronChatReceptorRows.row_source()))
    .union(cast(RowSource[LigandSideRows], IcellnetLigandRows.row_source()))
    .union(cast(RowSource[LigandSideRows], IcellnetReceptorRows.row_source()))
    .union(cast(RowSource[LigandSideRows], ConnectomedbLigandRows.row_source()))
    .union(cast(RowSource[LigandSideRows], ConnectomedbReceptorRows.row_source()))
    .union(cast(RowSource[LigandSideRows], RamiLigandRows.row_source()))
    .union(cast(RowSource[LigandSideRows], RamiReceptorRows.row_source()))
    .union(cast(RowSource[LigandSideRows], BaccinLigandRows.row_source()))
    .union(cast(RowSource[LigandSideRows], BaccinReceptorRows.row_source()))
)


molecules = sides.group_by(
    keys=LigandReceptorMoleculeKey,
    by=lambda row: {"symbol": row.symbol, "namespace": row.namespace},
)

molecule_key = molecules.shape.by


class LigandReceptorMolecules(DerivedRelation(molecules)):
    options = DerivedRelationOptions(
        name="ligand_receptor_molecules",
        contract=Contract(
            definition=Definition(
                grain="one row per molecule the ligand-receptor pairs name",
                identity=("symbol",),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the ligands and receptors the pairs name, one row each, so a "
                    "consumer can start from a molecule.",
                    limitations=(
                        Limitation(
                            "The key is the gene symbol with its system; a symbol "
                            "shared by two genes collapses to one row."
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "One row is one molecule named by at least one pair."
                    ),
                ),
            ),
        ),
    )

    symbol = computed_field(
        molecule_key.extract(lambda key: key.symbol),
        definition=FieldDefinition(
            "The molecule's gene symbol with its accession system."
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