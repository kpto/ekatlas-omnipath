"""The molecules the annotations are about, one row each."""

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

from project.relation.derived.annotation_molecules._genes import (
    AnnotatedGeneRows,
    ExoCartaGeneRows,
    VesiclepediaGeneRows,
    CgcGeneRows,
    TfCensusGeneRows,
    DiseasesGeneRows,
    PhobiusProteinRows,
    SlcGeneRows,
    PanglaodbGeneRows,
    HumanCellMapGeneRows,
    MatrisomeGeneRows,
    KinomeGeneRows,
    Almen2009ProteinRows,
    IntogenGeneRows,
    AdrecsDrugRows,
    Li2012SubstrateRows,
    GutmgeneGeneRows,
    Zhong2015GeneRows,
    AllianceGeneRows,
    RheaProteinRows,
    CelltypistGeneRows,
    GuidetopharmaGeneRows,
    LambertGeneRows,
    LncdiseaseGeneRows,
    LncrnadbGeneRows,
    KirouacSelfRenewalGeneRows,
    KirouacSecretedGeneRows,
    MacdbCompoundRows,
    UniprotProteinRows,
    Hormone2cellGeneRows,
    OregannoGeneRows,
    LocateProteinRows,
    KinclassGeneRows,
    CompartmentsGeneRows,
    GpcrdbGeneRows,
    HpmriGeneRows,
    TopdbProteinRows,
    ProgenyGeneRows,
    HumsavarProteinRows,
    IptmnetProteinRows,
    PsiteRegulatoryProteinRows,
    PsiteUbiquitinationProteinRows,
    AcetylationSiteProteinRows,
    MethylationSiteProteinRows,
    SumoylationSiteProteinRows,
    GlcnacSiteProteinRows,
    GalnacSiteProteinRows,
    PhosphorylationSiteProteinRows,
)


class AnnotationMoleculeKey(Shape):
    symbol: Selection[str]
    namespace: Selection[str]


# The side stages publish the same fields with the same types, so their rows
# stack; the cast states that shared read contract.
sides = (
    AnnotatedGeneRows.row_source()
    .union(cast(RowSource[AnnotatedGeneRows], IptmnetProteinRows.row_source()))
    .union(cast(RowSource[AnnotatedGeneRows], HumsavarProteinRows.row_source()))
    .union(cast(RowSource[AnnotatedGeneRows], ExoCartaGeneRows.row_source()))
    .union(cast(RowSource[AnnotatedGeneRows], VesiclepediaGeneRows.row_source()))
    .union(cast(RowSource[AnnotatedGeneRows], CgcGeneRows.row_source()))
    .union(cast(RowSource[AnnotatedGeneRows], TfCensusGeneRows.row_source()))
    .union(cast(RowSource[AnnotatedGeneRows], DiseasesGeneRows.row_source()))
    .union(cast(RowSource[AnnotatedGeneRows], PhobiusProteinRows.row_source()))
    .union(cast(RowSource[AnnotatedGeneRows], SlcGeneRows.row_source()))
    .union(cast(RowSource[AnnotatedGeneRows], PanglaodbGeneRows.row_source()))
    .union(cast(RowSource[AnnotatedGeneRows], HumanCellMapGeneRows.row_source()))
    .union(cast(RowSource[AnnotatedGeneRows], MatrisomeGeneRows.row_source()))
    .union(cast(RowSource[AnnotatedGeneRows], KinomeGeneRows.row_source()))
    .union(cast(RowSource[AnnotatedGeneRows], Almen2009ProteinRows.row_source()))
    .union(cast(RowSource[AnnotatedGeneRows], IntogenGeneRows.row_source()))
    .union(cast(RowSource[AnnotatedGeneRows], AdrecsDrugRows.row_source()))
    .union(cast(RowSource[AnnotatedGeneRows], Li2012SubstrateRows.row_source()))
    .union(cast(RowSource[AnnotatedGeneRows], GutmgeneGeneRows.row_source()))
    .union(cast(RowSource[AnnotatedGeneRows], Zhong2015GeneRows.row_source()))
    .union(cast(RowSource[AnnotatedGeneRows], AllianceGeneRows.row_source()))
    .union(cast(RowSource[AnnotatedGeneRows], RheaProteinRows.row_source()))
    .union(cast(RowSource[AnnotatedGeneRows], CelltypistGeneRows.row_source()))
    .union(cast(RowSource[AnnotatedGeneRows], GuidetopharmaGeneRows.row_source()))
    .union(cast(RowSource[AnnotatedGeneRows], LambertGeneRows.row_source()))
    .union(cast(RowSource[AnnotatedGeneRows], LncdiseaseGeneRows.row_source()))
    .union(cast(RowSource[AnnotatedGeneRows], LncrnadbGeneRows.row_source()))
    .union(cast(RowSource[AnnotatedGeneRows], KirouacSelfRenewalGeneRows.row_source()))
    .union(cast(RowSource[AnnotatedGeneRows], KirouacSecretedGeneRows.row_source()))
    .union(cast(RowSource[AnnotatedGeneRows], MacdbCompoundRows.row_source()))
    .union(cast(RowSource[AnnotatedGeneRows], UniprotProteinRows.row_source()))
    .union(cast(RowSource[AnnotatedGeneRows], Hormone2cellGeneRows.row_source()))
    .union(cast(RowSource[AnnotatedGeneRows], OregannoGeneRows.row_source()))
    .union(cast(RowSource[AnnotatedGeneRows], LocateProteinRows.row_source()))
    .union(cast(RowSource[AnnotatedGeneRows], KinclassGeneRows.row_source()))
    .union(cast(RowSource[AnnotatedGeneRows], CompartmentsGeneRows.row_source()))
    .union(cast(RowSource[AnnotatedGeneRows], GpcrdbGeneRows.row_source()))
    .union(cast(RowSource[AnnotatedGeneRows], HpmriGeneRows.row_source()))
    .union(cast(RowSource[AnnotatedGeneRows], TopdbProteinRows.row_source()))
    .union(cast(RowSource[AnnotatedGeneRows], ProgenyGeneRows.row_source()))
    .union(
        cast(
            RowSource[AnnotatedGeneRows],
            PsiteUbiquitinationProteinRows.row_source(),
        )
    )
    .union(
        cast(
            RowSource[AnnotatedGeneRows],
            PsiteRegulatoryProteinRows.row_source(),
        )
    )
    .union(
        cast(
            RowSource[AnnotatedGeneRows],
            AcetylationSiteProteinRows.row_source(),
        )
    )
    .union(
        cast(
            RowSource[AnnotatedGeneRows],
            MethylationSiteProteinRows.row_source(),
        )
    )
    .union(
        cast(
            RowSource[AnnotatedGeneRows],
            SumoylationSiteProteinRows.row_source(),
        )
    )
    .union(
        cast(
            RowSource[AnnotatedGeneRows],
            GlcnacSiteProteinRows.row_source(),
        )
    )
    .union(
        cast(
            RowSource[AnnotatedGeneRows],
            GalnacSiteProteinRows.row_source(),
        )
    )
    .union(
        cast(
            RowSource[AnnotatedGeneRows],
            PhosphorylationSiteProteinRows.row_source(),
        )
    )
)

molecules = sides.group_by(
    keys=AnnotationMoleculeKey,
    by=lambda row: {"symbol": row.symbol, "namespace": row.namespace},
)

molecule_key = molecules.shape.by


class AnnotationMolecules(DerivedRelation(molecules)):
    options = DerivedRelationOptions(
        name="annotation_molecules",
        contract=Contract(
            definition=Definition(
                grain="one row per molecule an annotation is about",
                identity=("symbol",),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the molecules the annotations are about, one row each, so a "
                    "consumer can start from a molecule.",
                    limitations=(
                        Limitation(
                            "The key is the identifier with its system; the same "
                            "molecule catalogued under another system is a second "
                            "molecule until an identity step resolves them."
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "One row is one molecule at least one annotation is about."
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
