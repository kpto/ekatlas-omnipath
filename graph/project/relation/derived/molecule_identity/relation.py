"""Each molecule key the graph can resolve onto a canonical molecule key."""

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
    computed_field,
)
from ekatlas.distribution.languages.data import RowSource

from project.relation.derived.molecule_identity._exocarta import (
    ExoCartaGeneToSymbolRows,
)
from project.relation.derived.molecule_identity._vesiclepedia import (
    VesiclepediaGeneToSymbolRows,
)
from project.relation.derived.molecule_identity._ensembl import (
    EnsemblGeneToSymbolRows,
)
from project.relation.derived.molecule_identity._isoforms import (
    VariantAccessionToEntryRows,
)
from project.relation.derived.molecule_identity._bigg import (
    BiggToChebiRows,
    BiggToHmdbRows,
    BiggToInchikeyRows,
    BiggToKeggRows,
    BiggToLipidmapsRows,
)
from project.relation.derived.molecule_identity._swisslipids import (
    SwisslipidsToChebiRows,
    SwisslipidsToHmdbRows,
    SwisslipidsToInchikeyRows,
    SwisslipidsToLipidmapsRows,
)
from project.relation.derived.molecule_identity._links import (
    ActionSymbolToAccessionRows,
    AdhesomeGeneToSymbolRows,
    AdhesomeSymbolToAccessionRows,
    HumsavarSymbolToAccessionRows,
    EntrezToSymbolRows,
    BindingDbPolymerToAccessionRows,
    ChemblTargetToAccessionRows,
    RampIdentifierToChemicalRows,
    RefmetToHmdbRows,
    RefmetToChebiRows,
    RefmetToKeggRows,
    RefmetToLipidmapsRows,
    RefmetToPubchemRows,
    RefmetToInchikeyRows,
    HmdbToChebiRows,
    IpiToAccessionRows,
    EnsemblGeneIdsToEntrezRows,
    AdrecsDrugbankToAccessionRows,
    AdrecsPubchemToAccessionRows,
    AdrecsMeshToAccessionRows,
    AdrecsKeggToAccessionRows,
    AdrecsTtdToAccessionRows,

    DipIdentifierToAccessionRows,
    DipPartnerIdentifierToAccessionRows,
    IdmapGeneToAccessionRows,
    IdmapSymbolToAccessionRows,
    IntactPartnerSymbolToAccessionRows,
    IntactSymbolToAccessionRows,
    MatrixPartnerSymbolToAccessionRows,
    MatrixSymbolToAccessionRows,
    NetworkIdentifierToSymbolRows,
    RegulatedIdentifierToSymbolRows,
    RegulatorIdentifierToSymbolRows,
    ScreenIdentifierToSymbolRows,
    ScreenPartnerIdentifierToSymbolRows,
    SpikeAccessionToIdentifierRows,
    SpikeIdentifierToSymbolRows,
    SymbolToAccessionRows,
    SecondaryAccessionToPrimaryRows,
    PhenolChebiToPubchemRows,
    LipidmapsToChebiRows,
    LipidmapsToPubchemRows,
    LipidmapsToInchiKeyRows,
    PubchemToPreferredRows,
    UnichemChemblToPubchemRows,
    HsmToChebiRows,
    HsmToKeggRows,
    HsmToPubchemRows,
    HsmToInchiKeyRows,
    HsmToDrugbankRows,
    HmdbArchiveToChebiRows,
    HmdbArchiveToKeggRows,
    HmdbArchiveToPubchemRows,
    HmdbArchiveToInchiKeyRows,
    HmdbArchiveToDrugbankRows,
    SwissprotToEntrezRows,
    SwissprotToRefseqRows,
    SwissprotNameToAccessionRows,
    Recon3dGeneToEntrezRows,
    Imm1415GeneToEntrezRows,
    MetanetxToMnxRows,
)


# The two link stages publish the same three fields with the same types, so their
# rows stack; the cast states that one shared read contract.
links = (
    EntrezToSymbolRows.row_source()
    .union(cast(RowSource[EntrezToSymbolRows], SymbolToAccessionRows.row_source()))
    .union(
        cast(
            RowSource[EntrezToSymbolRows],
            AdhesomeGeneToSymbolRows.row_source(),
        )
    )
    .union(
        cast(
            RowSource[EntrezToSymbolRows],
            AdhesomeSymbolToAccessionRows.row_source(),
        )
    )
    .union(
        cast(
            RowSource[EntrezToSymbolRows],
            HumsavarSymbolToAccessionRows.row_source(),
        )
    )
    .union(
        cast(RowSource[EntrezToSymbolRows], ActionSymbolToAccessionRows.row_source())
    )
    .union(
        cast(
            RowSource[EntrezToSymbolRows],
            NetworkIdentifierToSymbolRows.row_source(),
        )
    )
    .union(
        cast(
            RowSource[EntrezToSymbolRows],
            ScreenIdentifierToSymbolRows.row_source(),
        )
    )
    .union(
        cast(
            RowSource[EntrezToSymbolRows],
            ScreenPartnerIdentifierToSymbolRows.row_source(),
        )
    )
    .union(
        cast(RowSource[EntrezToSymbolRows], SpikeIdentifierToSymbolRows.row_source())
    )
    .union(
        cast(
            RowSource[EntrezToSymbolRows],
            SpikeAccessionToIdentifierRows.row_source(),
        )
    )
    .union(
        cast(
            RowSource[EntrezToSymbolRows],
            RegulatorIdentifierToSymbolRows.row_source(),
        )
    )
    .union(
        cast(
            RowSource[EntrezToSymbolRows],
            RegulatedIdentifierToSymbolRows.row_source(),
        )
    )
    .union(
        cast(
            RowSource[EntrezToSymbolRows],
            MatrixSymbolToAccessionRows.row_source(),
        )
    )
    .union(
        cast(
            RowSource[EntrezToSymbolRows],
            MatrixPartnerSymbolToAccessionRows.row_source(),
        )
    )
    .union(
        cast(RowSource[EntrezToSymbolRows], IntactSymbolToAccessionRows.row_source())
    )
    .union(
        cast(
            RowSource[EntrezToSymbolRows],
            IntactPartnerSymbolToAccessionRows.row_source(),
        )
    )
    .union(
        cast(RowSource[EntrezToSymbolRows], DipIdentifierToAccessionRows.row_source())
    )
    .union(
        cast(
            RowSource[EntrezToSymbolRows],
            DipPartnerIdentifierToAccessionRows.row_source(),
        )
    )
    .union(
        cast(
            RowSource[EntrezToSymbolRows],
            BindingDbPolymerToAccessionRows.row_source(),
        )
    )
    .union(
        cast(RowSource[EntrezToSymbolRows], ChemblTargetToAccessionRows.row_source())
    )
    .union(
        cast(RowSource[EntrezToSymbolRows], RampIdentifierToChemicalRows.row_source())
    )
    .union(cast(RowSource[EntrezToSymbolRows], RefmetToHmdbRows.row_source()))
    .union(cast(RowSource[EntrezToSymbolRows], RefmetToChebiRows.row_source()))
    .union(cast(RowSource[EntrezToSymbolRows], RefmetToKeggRows.row_source()))
    .union(cast(RowSource[EntrezToSymbolRows], RefmetToLipidmapsRows.row_source()))
    .union(cast(RowSource[EntrezToSymbolRows], RefmetToPubchemRows.row_source()))
    .union(cast(RowSource[EntrezToSymbolRows], RefmetToInchikeyRows.row_source()))
    .union(cast(RowSource[EntrezToSymbolRows], HmdbToChebiRows.row_source()))
    .union(cast(RowSource[EntrezToSymbolRows], IpiToAccessionRows.row_source()))
    .union(
        cast(RowSource[EntrezToSymbolRows], EnsemblGeneIdsToEntrezRows.row_source())
    )
    .union(
        cast(RowSource[EntrezToSymbolRows], AdrecsDrugbankToAccessionRows.row_source())
    )
    .union(
        cast(RowSource[EntrezToSymbolRows], AdrecsPubchemToAccessionRows.row_source())
    )
    .union(
        cast(RowSource[EntrezToSymbolRows], AdrecsMeshToAccessionRows.row_source())
    )
    .union(
        cast(RowSource[EntrezToSymbolRows], AdrecsKeggToAccessionRows.row_source())
    )
    .union(
        cast(RowSource[EntrezToSymbolRows], AdrecsTtdToAccessionRows.row_source())
    )
    .union(cast(RowSource[EntrezToSymbolRows], BiggToChebiRows.row_source()))
    .union(cast(RowSource[EntrezToSymbolRows], BiggToHmdbRows.row_source()))
    .union(cast(RowSource[EntrezToSymbolRows], BiggToKeggRows.row_source()))
    .union(cast(RowSource[EntrezToSymbolRows], BiggToInchikeyRows.row_source()))
    .union(cast(RowSource[EntrezToSymbolRows], BiggToLipidmapsRows.row_source()))
    .union(
        cast(
            RowSource[EntrezToSymbolRows],
            VariantAccessionToEntryRows.row_source(),
        )
    )
    .union(
        cast(
            RowSource[EntrezToSymbolRows],
            EnsemblGeneToSymbolRows.row_source(),
        )
    )
    .union(
        cast(
            RowSource[EntrezToSymbolRows],
            ExoCartaGeneToSymbolRows.row_source(),
        )
    )
    .union(
        cast(
            RowSource[EntrezToSymbolRows],
            VesiclepediaGeneToSymbolRows.row_source(),
        )
    )
    .union(
        cast(
            RowSource[EntrezToSymbolRows],
            SecondaryAccessionToPrimaryRows.row_source(),
        )
    )
    .union(
        cast(
            RowSource[EntrezToSymbolRows],
            PhenolChebiToPubchemRows.row_source(),
        )
    )
    .union(
        cast(
            RowSource[EntrezToSymbolRows],
            LipidmapsToChebiRows.row_source(),
        )
    )
    .union(
        cast(
            RowSource[EntrezToSymbolRows],
            LipidmapsToPubchemRows.row_source(),
        )
    )
    .union(
        cast(
            RowSource[EntrezToSymbolRows],
            LipidmapsToInchiKeyRows.row_source(),
        )
    )
    .union(
        cast(
            RowSource[EntrezToSymbolRows],
            PubchemToPreferredRows.row_source(),
        )
    )
    .union(
        cast(
            RowSource[EntrezToSymbolRows],
            UnichemChemblToPubchemRows.row_source(),
        )
    )
    .union(cast(RowSource[EntrezToSymbolRows], HsmToChebiRows.row_source()))
    .union(cast(RowSource[EntrezToSymbolRows], HsmToKeggRows.row_source()))
    .union(cast(RowSource[EntrezToSymbolRows], HsmToPubchemRows.row_source()))
    .union(cast(RowSource[EntrezToSymbolRows], HsmToInchiKeyRows.row_source()))
    .union(cast(RowSource[EntrezToSymbolRows], HsmToDrugbankRows.row_source()))
    .union(cast(RowSource[EntrezToSymbolRows], HmdbArchiveToChebiRows.row_source()))
    .union(cast(RowSource[EntrezToSymbolRows], HmdbArchiveToKeggRows.row_source()))
    .union(cast(RowSource[EntrezToSymbolRows], HmdbArchiveToPubchemRows.row_source()))
    .union(cast(RowSource[EntrezToSymbolRows], HmdbArchiveToInchiKeyRows.row_source()))
    .union(cast(RowSource[EntrezToSymbolRows], HmdbArchiveToDrugbankRows.row_source()))
    .union(cast(RowSource[EntrezToSymbolRows], SwissprotToEntrezRows.row_source()))
    .union(cast(RowSource[EntrezToSymbolRows], SwissprotToRefseqRows.row_source()))
    .union(cast(RowSource[EntrezToSymbolRows], SwissprotNameToAccessionRows.row_source()))
    .union(cast(RowSource[EntrezToSymbolRows], Recon3dGeneToEntrezRows.row_source()))
    .union(cast(RowSource[EntrezToSymbolRows], Imm1415GeneToEntrezRows.row_source()))
    .union(cast(RowSource[EntrezToSymbolRows], MetanetxToMnxRows.row_source()))

    .union(
        cast(RowSource[EntrezToSymbolRows], IdmapSymbolToAccessionRows.row_source())
    )
    .union(
        cast(RowSource[EntrezToSymbolRows], IdmapGeneToAccessionRows.row_source())
    )
    .union(
        cast(RowSource[EntrezToSymbolRows], SwisslipidsToChebiRows.row_source())
    )
    .union(
        cast(RowSource[EntrezToSymbolRows], SwisslipidsToLipidmapsRows.row_source())
    )
    .union(
        cast(RowSource[EntrezToSymbolRows], SwisslipidsToHmdbRows.row_source())
    )
    .union(
        cast(RowSource[EntrezToSymbolRows], SwisslipidsToInchikeyRows.row_source())
    )
    .distinct()
)


class MoleculeIdentity(DerivedRelation(links)):
    options = DerivedRelationOptions(
        name="molecule_identity",
        contract=Contract(
            definition=Definition(
                grain="one row per molecule key and the canonical key it resolves to",
                identity=("source_symbol", "canonical_symbol"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read which of the graph's own molecule keys denote one molecule, "
                    "so a consumer can treat two accessions of one molecule as one and "
                    "a differential comparison can line two builds up.",
                    limitations=(
                        Limitation(
                            "Only the systems the authority maps are resolved: a molecule "
                            "whose systems the authority does not cross-reference is "
                            "left as its own key."
                        ),
                        Limitation(
                            "The canonical form is the accession system, so a molecule "
                            "the authority states no accession for has no canonical "
                            "form and is absent here."
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "One row states that one molecule key and one canonical key "
                        "denote one molecule, because one source states them together."
                    ),
                ),
            ),
        ),
    )

    source_symbol = computed_field(
        links.shape.source_symbol,
        definition=FieldDefinition(
            "The molecule key as the graph publishes it."
        ),
        meaning=Omitted,
    )
    canonical_symbol = computed_field(
        links.shape.canonical_symbol,
        definition=FieldDefinition(
            "The canonical molecule key the published key resolves to."
        ),
        meaning=Omitted,
    )
