"""Every molecule the graph's relations name, one row each."""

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

from project.relation.derived.action_molecules.relation import ActionMolecules
from project.relation.derived.annotation_molecules.relation import (
    AnnotationMolecules,
)
from project.relation.derived.complex_molecules.relation import ComplexMolecules
from project.relation.derived.havugimana_molecules.relation import (
    HavugimanaMolecules,
)
from project.relation.derived.humap_molecules.relation import HumapMolecules
from project.relation.derived.compleat_molecules.relation import (
    CompleatMolecules,
)
from project.relation.derived.expression_molecules.relation import (
    ExpressionMolecules,
)
from project.relation.derived.identity_molecules.relation import IdentityMolecules
from project.relation.derived.interaction_molecules.relation import (
    InteractionMolecules,
)
from project.relation.derived.ligand_receptor_molecules.relation import (
    LigandReceptorMolecules,
)
from project.relation.derived.microrna_target_molecules.relation import (
    MicroRnaTargetMolecules,
)
from project.relation.derived.modified_molecules.relation import ModifiedMolecules
from project.relation.derived.pathway_molecules.relation import PathwayMolecules
from project.relation.derived.regulation_molecules.relation import (
    RegulationMolecules,
)
from project.relation.derived.clinvar_molecules.relation import ClinVarMolecules
from project.relation.derived.ddinter_molecules.relation import DdinterMolecules
from project.relation.derived.twosides_molecules.relation import TwosidesMolecules
from project.relation.derived.wikipathways_molecules.relation import (
    WikipathwaysMolecules,
)
from project.relation.derived.stitch_molecules.relation import StitchMolecules
from project.relation.derived.dbptm_molecules.relation import DbptmMolecules
from project.relation.derived.depod_molecules.relation import DepodMolecules
from project.relation.derived.goa_molecules.relation import GoaMolecules
from project.relation.derived.hpo_molecules.relation import HpoMolecules
from project.relation.derived.mebocost_molecules.relation import (
    MebocostMolecules,
)
from project.relation.derived.elm_molecules.relation import ElmMolecules
from project.relation.derived.adhesome_molecules.relation import (
    AdhesomeMolecules,
)
from project.relation.derived.kegg_molecules.relation import KeggMolecules
from project.relation.derived.pfocr_molecules.relation import PfocrMolecules
from project.relation.derived.msigdb_molecules.relation import MsigdbMolecules
from project.relation.derived.pfocr_chemical_molecules.relation import (
    PfocrChemicalMolecules,
)
from project.relation.derived.reactome_molecules.relation import ReactomeMolecules
from project.relation.derived.proteomemap_molecules.relation import (
    ProteomeMapMolecules,
)
from project.relation.derived.interpro_molecules.relation import (
    InterproMolecules,
)
from project.relation.derived.metachatdb_molecules.relation import (
    MetachatdbMolecules,
)
from project.relation.derived.offsides_molecules.relation import OffsidesMolecules
from project.relation.derived.pfam_molecules.relation import PfamMolecules
from project.relation.derived.role_molecules.relation import RoleMolecules
from project.relation.derived.scconnect_molecules.relation import (
    ScconnectMolecules,
)
from project.relation.derived.sider_molecules.relation import SiderMolecules
from project.relation.derived.structure_molecules.relation import (
    StructureMolecules,
)
from project.relation.derived.target_molecules.relation import TargetMolecules


class MoleculeIdentityKey(Shape):
    symbol: Selection[str]
    namespace: Selection[str]


# Every per-source molecule relation publishes the same two fields in the same
# order, so their rows stack; the casts state that one shared read contract.
sources = (
    RegulationMolecules.row_source()
    .union(cast(RowSource[RegulationMolecules], ActionMolecules.row_source()))
    .union(cast(RowSource[RegulationMolecules], ModifiedMolecules.row_source()))
    .union(cast(RowSource[RegulationMolecules], ComplexMolecules.row_source()))
    .union(
        cast(RowSource[RegulationMolecules], HavugimanaMolecules.row_source())
    )
    .union(cast(RowSource[RegulationMolecules], HumapMolecules.row_source()))
    .union(
        cast(RowSource[RegulationMolecules], CompleatMolecules.row_source())
    )
    .union(cast(RowSource[RegulationMolecules], AnnotationMolecules.row_source()))
    .union(cast(RowSource[RegulationMolecules], InteractionMolecules.row_source()))
    .union(
        cast(RowSource[RegulationMolecules], LigandReceptorMolecules.row_source())
    )
    .union(cast(RowSource[RegulationMolecules], PathwayMolecules.row_source()))
    .union(cast(RowSource[RegulationMolecules], RoleMolecules.row_source()))
    .union(cast(RowSource[RegulationMolecules], TargetMolecules.row_source()))
    .union(
        cast(RowSource[RegulationMolecules], MicroRnaTargetMolecules.row_source())
    )
    .union(cast(RowSource[RegulationMolecules], IdentityMolecules.row_source()))
    .union(cast(RowSource[RegulationMolecules], StructureMolecules.row_source()))
    .union(cast(RowSource[RegulationMolecules], ExpressionMolecules.row_source()))
    .union(cast(RowSource[RegulationMolecules], SiderMolecules.row_source()))
    .union(cast(RowSource[RegulationMolecules], HpoMolecules.row_source()))
    .union(cast(RowSource[RegulationMolecules], DdinterMolecules.row_source()))
    .union(cast(RowSource[RegulationMolecules], TwosidesMolecules.row_source()))
    .union(cast(RowSource[RegulationMolecules], WikipathwaysMolecules.row_source()))
    .union(cast(RowSource[RegulationMolecules], StitchMolecules.row_source()))
    .union(cast(RowSource[RegulationMolecules], OffsidesMolecules.row_source()))
    .union(cast(RowSource[RegulationMolecules], ClinVarMolecules.row_source()))
    .union(cast(RowSource[RegulationMolecules], GoaMolecules.row_source()))
    .union(cast(RowSource[RegulationMolecules], DepodMolecules.row_source()))
    .union(cast(RowSource[RegulationMolecules], DbptmMolecules.row_source()))
    .union(cast(RowSource[RegulationMolecules], ScconnectMolecules.row_source()))
    .union(cast(RowSource[RegulationMolecules], PfamMolecules.row_source()))
    .union(cast(RowSource[RegulationMolecules], MetachatdbMolecules.row_source()))
    .union(cast(RowSource[RegulationMolecules], InterproMolecules.row_source()))
    .union(cast(RowSource[RegulationMolecules], ElmMolecules.row_source()))
    .union(cast(RowSource[RegulationMolecules], KeggMolecules.row_source()))
    .union(cast(RowSource[RegulationMolecules], PfocrMolecules.row_source()))
    .union(
        cast(
            RowSource[RegulationMolecules],
            PfocrChemicalMolecules.row_source(),
        )
    )
    .union(cast(RowSource[RegulationMolecules], MsigdbMolecules.row_source()))
    .union(cast(RowSource[RegulationMolecules], ReactomeMolecules.row_source()))
    .union(cast(RowSource[RegulationMolecules], ProteomeMapMolecules.row_source()))
    .union(cast(RowSource[RegulationMolecules], AdhesomeMolecules.row_source()))
    .union(cast(RowSource[RegulationMolecules], MebocostMolecules.row_source()))
)

molecules = sources.group_by(
    keys=MoleculeIdentityKey,
    by=lambda row: {"symbol": row.symbol, "namespace": row.namespace},
)

molecule_identity = molecules.shape.by


class Molecules(DerivedRelation(molecules)):
    options = DerivedRelationOptions(
        name="molecules",
        contract=Contract(
            definition=Definition(
                grain="one row per molecule any relation of this graph names",
                identity=("symbol",),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read every molecule the graph's relations name, one row each, so "
                    "a consumer can start from a molecule and reach everything "
                    "asserted about it.",
                    limitations=(
                        Limitation(
                            "A molecule is keyed by the accession and system a source "
                            "states; the same molecule catalogued under two systems "
                            "appears once per system. The molecule_identity relation "
                            "states which keys denote one molecule."
                        ),
                        Limitation(
                            "Most molecules the identity relation names carry only "
                            "their identity; a consumer must read the identity edge "
                            "before treating one as carrying prior knowledge."
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "One row is one molecule named by at least one relation of this "
                        "graph."
                    ),
                ),
            ),
        ),
    )

    symbol = computed_field(
        molecule_identity.extract(lambda key: key.symbol),
        definition=FieldDefinition(
            "The molecule's accession with its accession system, as the source "
            "states them."
        ),
        meaning=Omitted,
    )
    namespace = computed_field(
        molecule_identity.extract(lambda key: key.namespace),
        definition=FieldDefinition(
            "The accession system the molecule's accession belongs to."
        ),
        meaning=Omitted,
    )
