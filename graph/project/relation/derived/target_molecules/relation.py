"""The molecules the drug-gene interactions name, one row each."""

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

from project.relation.derived.target_molecules._sides import (
    CancerdrugsDrugRows,
    CancerdrugsTargetRows,
    DrugCentralDrugRows,
    DrugCentralTargetRows,
    DrugSideRows,
    GeneSideRows,
    GtpLigandRows,
    GtpTargetRows,
)


class TargetMoleculeKey(Shape):
    symbol: Selection[str]
    namespace: Selection[str]


# The two side stages publish the same fields with the same types, so the union
# of their rows is well formed; the cast states that shared read contract.
sides = (
    GeneSideRows.row_source()
    .union(cast(RowSource[GeneSideRows], DrugSideRows.row_source()))
    .union(cast(RowSource[GeneSideRows], DrugCentralDrugRows.row_source()))
    .union(cast(RowSource[GeneSideRows], DrugCentralTargetRows.row_source()))
    .union(cast(RowSource[GeneSideRows], GtpLigandRows.row_source()))
    .union(cast(RowSource[GeneSideRows], GtpTargetRows.row_source()))
    .union(cast(RowSource[GeneSideRows], CancerdrugsDrugRows.row_source()))
    .union(cast(RowSource[GeneSideRows], CancerdrugsTargetRows.row_source()))
)

molecules = sides.group_by(
    keys=TargetMoleculeKey,
    by=lambda row: {"symbol": row.symbol, "namespace": row.namespace},
)

molecule_key = molecules.shape.by


class TargetMolecules(DerivedRelation(molecules)):
    options = DerivedRelationOptions(
        name="target_molecules",
        contract=Contract(
            definition=Definition(
                grain="one row per molecule the drug-gene interactions name",
                identity=("symbol",),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the genes and drugs the interactions name, one row each, so "
                    "a consumer can start from a gene or from a small molecule.",
                    limitations=(
                        Limitation(
                            "A gene is keyed by its symbol in the HGNC system and a "
                            "drug by the identifier and system the resource states, so "
                            "the same gene under another system is a second molecule "
                            "until an identity step resolves them."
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
            "The molecule's gene symbol or drug identifier, with its system."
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
