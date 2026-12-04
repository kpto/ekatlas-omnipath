"""Project each association or site row onto the molecule it is about."""

from ekatlas import (
    Definition,
    Omitted,
    Stage,
    StageOptions,
    computed_field,
    value_expression,
)

from project.relation.source.disgenet.gene_disease import DisgenetAssociations
from project.relation.derived.humsavar_variants.relation import (
    HumsavarVariants,
)
from project.relation.source.exocarta.cargo import ExoCartaCargo
from project.relation.source.vesiclepedia.cargo import VesiclepediaCargo
from project.relation.source.cgc.genes import CgcGenes
from project.relation.source.diseases.associations import DiseasesRows
from project.relation.source.phobius.topology import PhobiusRows
from project.relation.source.panglaodb.markers import PanglaodbRows
from project.relation.source.humancellmap.localizations import HumanCellMapRows
from project.relation.source.matrisome.genes import MatrisomeRows
from project.relation.source.kinome.kinases import KinomeRows
from project.relation.source.almen2009.classes import Almen2009Rows
from project.relation.source.intogen.genes import IntogenGenes
from project.relation.source.adrecs.drug_adr import AdrecsDrugAdr
from project.relation.derived.li2012_annotations.relation import Li2012Annotations
from project.relation.derived.gutmgene_annotations.relation import (
    GutmgeneAnnotations,
)
from project.relation.derived.zhong2015_annotations.relation import (
    Zhong2015Annotations,
)
from project.relation.derived.alliance_ortholog_annotations.relation import (
    AllianceOrthologAnnotations,
)
from project.relation.derived.rhea_annotations.relation import RheaAnnotations
from project.relation.derived.celltypist_annotations.relation import (
    CelltypistAnnotations,
)
from project.relation.derived.guidetopharma_annotations.relation import (
    GuidetopharmaAnnotations,
)
from project.relation.derived.lambert_tf_annotations.relation import (
    LambertTfAnnotations,
)
from project.relation.derived.lncdisease_annotations.relation import (
    LncdiseaseAnnotations,
)
from project.relation.derived.lncrnadb_annotations.relation import (
    LncrnadbAnnotations,
)
from project.relation.source.kirouac2010_selfrenewal.rows import KirouacSelfRenewal
from project.relation.source.kirouac2010_secreted.rows import KirouacSecreted
from project.relation.derived.macdb_groups.relation import MacdbGroups
from project.relation.derived.uniprot_annotations.relation import UniprotAnnotations
from project.relation.derived.hormone2cell_annotations.relation import (
    Hormone2cellAnnotations,
)
from project.relation.derived.oreganno_annotations.relation import (
    OregannoAnnotations,
)
from project.relation.derived.locate_annotations.relation import LocateAnnotations
from project.relation.derived.kinclass_annotations.relation import (
    KinclassAnnotations,
)
from project.relation.source.compartments.human import CompartmentsHumanRows
from project.relation.source.gpcrdb.receptors import GpcrdbReceptors
from project.relation.source.hpmri.receptors import HpmriReceptors
from project.relation.source.topdb.entries import TopdbEntries
from project.relation.source.progeny.model import ProgenyRows
from project.relation.derived.slc_substrates.relation import SlcSubstrates
from project.relation.source.vaquerizales2009.transcription_factors import (
    VaquerizalesRows,
)


cgc_genes = CgcGenes.row_source()
tf_census = VaquerizalesRows.row_source()
diseases = DiseasesRows.row_source()
topology = PhobiusRows.row_source()
markers = PanglaodbRows.row_source()
localizations = HumanCellMapRows.row_source()
matrix_genes = MatrisomeRows.row_source()
kinases = KinomeRows.row_source()
classes = Almen2009Rows.row_source()
driver_genes = IntogenGenes.row_source()
adverse_drugs = AdrecsDrugAdr.row_source()
predicted_sites = Li2012Annotations.row_source()
microbe_effects = GutmgeneAnnotations.row_source()
cancer_molecules = Zhong2015Annotations.row_source()
orthologs = AllianceOrthologAnnotations.row_source()
reactions = RheaAnnotations.row_source()
cell_types = CelltypistAnnotations.row_source()
ligand_targets = GuidetopharmaAnnotations.row_source()
transcription_factors = LambertTfAnnotations.row_source()
rna_associations = LncdiseaseAnnotations.row_source()
rna_components = LncrnadbAnnotations.row_source()
self_renewal_genes = KirouacSelfRenewal.row_source()
secreted_genes = KirouacSecreted.row_source()
compound_groups = MacdbGroups.row_source()
enzyme_classes = UniprotAnnotations.row_source()
endocrine_genes = Hormone2cellAnnotations.row_source()
regulatory_elements = OregannoAnnotations.row_source()
locate_locations = LocateAnnotations.row_source()
kinase_classes = KinclassAnnotations.row_source()
localizations_integrated = CompartmentsHumanRows.row_source()
receptors = GpcrdbReceptors.row_source()
receptome = HpmriReceptors.row_source()
topologies = TopdbEntries.row_source()
pathway_weights = ProgenyRows.row_source()
carriers = SlcSubstrates.row_source()
from project.relation.source.iptmnet.ptm_sites import IptmnetSites
from project.relation.source.psite_reg.sites import PsiteRegulatorySites
from project.relation.source.psite_ub.sites import PsiteUbiquitinationSites
from project.relation.source.psite_ac.sites import AcetylationSiteRows
from project.relation.source.psite_me.sites import MethylationSiteRows
from project.relation.source.psite_sm.sites import SumoylationSiteRows
from project.relation.source.psite_gl.sites import GlcnacSiteRows
from project.relation.source.psite_ga.sites import GalnacSiteRows
from project.relation.source.psite_p.sites import PhosphorylationSiteRows


associations = DisgenetAssociations.row_source()
sites = IptmnetSites.row_source()
variants = HumsavarVariants.row_source()
sites_ub = PsiteUbiquitinationSites.row_source()
cargo = ExoCartaCargo.row_source()
vesicle_cargo = VesiclepediaCargo.row_source()
regulatory = PsiteRegulatorySites.row_source()
sites_psite_ac = AcetylationSiteRows.row_source()
sites_psite_me = MethylationSiteRows.row_source()
sites_psite_sm = SumoylationSiteRows.row_source()
sites_psite_gl = GlcnacSiteRows.row_source()
sites_psite_ga = GalnacSiteRows.row_source()
sites_psite_p = PhosphorylationSiteRows.row_source()


class AnnotatedGeneRows(Stage(associations)):
    options = StageOptions(
        name="annotated_gene_rows",
        definition=Definition(
            grain="one row per gene, disease and asserting curation",
            identity=("anchor_key",),
        ),
    )

    anchor_key = computed_field(
        associations.shape.geneid.alter_rows().drop_null()
        .append("::")
        .append(associations.shape.diseaseid.alter_rows().drop_null())
        .append("::")
        .append(associations.shape.source.alter_rows().drop_null()),
        meaning=Omitted,
    )
    symbol = computed_field(
        value_expression("ENTREZ:").append(
            associations.shape.geneid.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )
    namespace = computed_field(value_expression("ENTREZ"), meaning=Omitted)


class IptmnetProteinRows(Stage(sites)):
    options = StageOptions(
        name="iptmnet_protein_rows",
        definition=Definition(
            grain="one row per site and attributed source",
            identity=("anchor_key",),
        ),
    )

    anchor_key = computed_field(
        sites.shape.accession.alter_rows().drop_null()
        .append("::")
        .append(sites.shape.residue.alter_rows().drop_null())
        .append("::")
        .append(sites.shape.modification_type.alter_rows().drop_null())
        .append("::")
        .append(sites.shape.source_identifier.default_to("")),
        meaning=Omitted,
    )
    symbol = computed_field(
        value_expression("UNIPROT:").append(
            sites.shape.accession.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )
    namespace = computed_field(value_expression("UNIPROT"), meaning=Omitted)


class HumsavarProteinRows(Stage(variants)):
    options = StageOptions(
        name="humsavar_protein_rows",
        definition=Definition(
            grain="one row per variant",
            identity=("anchor_key",),
        ),
    )

    anchor_key = computed_field(
        variants.shape.ft_id, meaning=Omitted
    )
    symbol = computed_field(
        value_expression("UNIPROT:").append(
            variants.shape.accession
        ),
        meaning=Omitted,
    )
    namespace = computed_field(value_expression("UNIPROT"), meaning=Omitted)


class PsiteUbiquitinationProteinRows(Stage(sites_ub)):
    options = StageOptions(
        name="psite_ubiquitination_protein_rows",
        definition=Definition(
            grain="one row per site",
            identity=("anchor_key",),
        ),
    )

    anchor_key = computed_field(
        sites_ub.shape.site_grp_id.alter_rows().drop_null(), meaning=Omitted
    )
    symbol = computed_field(
        value_expression("UNIPROT:").append(
            sites_ub.shape.acc_id.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )
    namespace = computed_field(value_expression("UNIPROT"), meaning=Omitted)


class AcetylationSiteProteinRows(Stage(sites_psite_ac)):
    options = StageOptions(
        name="psite_ac_protein_rows",
        definition=Definition(
            grain="one row per site",
            identity=("anchor_key",),
        ),
    )

    anchor_key = computed_field(
        sites_psite_ac.shape.site_grp_id.alter_rows().drop_null(), meaning=Omitted
    )
    symbol = computed_field(
        value_expression("UNIPROT:").append(
            sites_psite_ac.shape.acc_id.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )
    namespace = computed_field(value_expression("UNIPROT"), meaning=Omitted)



class MethylationSiteProteinRows(Stage(sites_psite_me)):
    options = StageOptions(
        name="psite_me_protein_rows",
        definition=Definition(
            grain="one row per site",
            identity=("anchor_key",),
        ),
    )

    anchor_key = computed_field(
        sites_psite_me.shape.site_grp_id.alter_rows().drop_null(), meaning=Omitted
    )
    symbol = computed_field(
        value_expression("UNIPROT:").append(
            sites_psite_me.shape.acc_id.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )
    namespace = computed_field(value_expression("UNIPROT"), meaning=Omitted)



class SumoylationSiteProteinRows(Stage(sites_psite_sm)):
    options = StageOptions(
        name="psite_sm_protein_rows",
        definition=Definition(
            grain="one row per site",
            identity=("anchor_key",),
        ),
    )

    anchor_key = computed_field(
        sites_psite_sm.shape.site_grp_id.alter_rows().drop_null(), meaning=Omitted
    )
    symbol = computed_field(
        value_expression("UNIPROT:").append(
            sites_psite_sm.shape.acc_id.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )
    namespace = computed_field(value_expression("UNIPROT"), meaning=Omitted)



class GlcnacSiteProteinRows(Stage(sites_psite_gl)):
    options = StageOptions(
        name="psite_gl_protein_rows",
        definition=Definition(
            grain="one row per site",
            identity=("anchor_key",),
        ),
    )

    anchor_key = computed_field(
        sites_psite_gl.shape.site_grp_id.alter_rows().drop_null(), meaning=Omitted
    )
    symbol = computed_field(
        value_expression("UNIPROT:").append(
            sites_psite_gl.shape.acc_id.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )
    namespace = computed_field(value_expression("UNIPROT"), meaning=Omitted)



class GalnacSiteProteinRows(Stage(sites_psite_ga)):
    options = StageOptions(
        name="psite_ga_protein_rows",
        definition=Definition(
            grain="one row per site",
            identity=("anchor_key",),
        ),
    )

    anchor_key = computed_field(
        sites_psite_ga.shape.site_grp_id.alter_rows().drop_null(), meaning=Omitted
    )
    symbol = computed_field(
        value_expression("UNIPROT:").append(
            sites_psite_ga.shape.acc_id.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )
    namespace = computed_field(value_expression("UNIPROT"), meaning=Omitted)



class PhosphorylationSiteProteinRows(Stage(sites_psite_p)):
    options = StageOptions(
        name="psite_p_protein_rows",
        definition=Definition(
            grain="one row per site",
            identity=("anchor_key",),
        ),
    )

    anchor_key = computed_field(
        sites_psite_p.shape.site_grp_id.alter_rows().drop_null(), meaning=Omitted
    )
    symbol = computed_field(
        value_expression("UNIPROT:").append(
            sites_psite_p.shape.acc_id.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )
    namespace = computed_field(value_expression("UNIPROT"), meaning=Omitted)


class PsiteRegulatoryProteinRows(Stage(regulatory)):
    options = StageOptions(
        name="psite_regulatory_protein_rows",
        definition=Definition(
            grain="one row per site",
            identity=("anchor_key",),
        ),
    )

    anchor_key = computed_field(
        regulatory.shape.site_grp_id.alter_rows().drop_null(), meaning=Omitted
    )
    symbol = computed_field(
        value_expression("UNIPROT:").append(
            regulatory.shape.acc_id.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )
    namespace = computed_field(value_expression("UNIPROT"), meaning=Omitted)


class ExoCartaGeneRows(Stage(cargo)):
    options = StageOptions(
        name="exocarta_gene_rows",
        definition=Definition(
            grain="one row per cargo row, naming the gene",
            identity=("anchor_key",),
        ),
    )

    anchor_key = computed_field(
        cargo.shape.content_id.alter_rows().drop_null(), meaning=Omitted
    )
    symbol = computed_field(
        value_expression("HGNC:").append(cargo.shape.gene_symbol.alter_rows().drop_null()),
        meaning=Omitted,
    )
    namespace = computed_field(value_expression("HGNC"), meaning=Omitted)


class VesiclepediaGeneRows(Stage(vesicle_cargo)):
    options = StageOptions(
        name="vesiclepedia_gene_rows",
        definition=Definition(
            grain="one row per cargo row, naming the gene",
            identity=("anchor_key",),
        ),
    )

    anchor_key = computed_field(
        vesicle_cargo.shape.content_id.alter_rows().drop_null(), meaning=Omitted
    )
    symbol = computed_field(
        value_expression("HGNC:").append(
            vesicle_cargo.shape.gene_symbol.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )
    namespace = computed_field(value_expression("HGNC"), meaning=Omitted)


class CgcGeneRows(Stage(cgc_genes)):
    options = StageOptions(
        name="cgc_gene_rows",
        definition=Definition(
            grain="one row per cancer gene, naming the gene",
            identity=("anchor_key",),
        ),
    )

    anchor_key = computed_field(
        cgc_genes.shape.gene_symbol.alter_rows().drop_null(), meaning=Omitted
    )
    symbol = computed_field(
        value_expression("HGNC:").append(
            cgc_genes.shape.gene_symbol.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )
    namespace = computed_field(value_expression("HGNC"), meaning=Omitted)


class TfCensusGeneRows(Stage(tf_census)):
    options = StageOptions(
        name="tf_census_gene_rows",
        definition=Definition(
            grain="one row per census locus, naming the gene",
            identity=("anchor_key",),
        ),
    )

    anchor_key = computed_field(
        tf_census.shape.ensembl_id.alter_rows().drop_null(), meaning=Omitted
    )
    symbol = computed_field(
        value_expression("HGNC:").append(
            tf_census.shape.hgnc_symbol.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )
    namespace = computed_field(value_expression("HGNC"), meaning=Omitted)


class DiseasesGeneRows(Stage(diseases)):
    options = StageOptions(
        name="diseases_gene_rows",
        definition=Definition(
            grain="one row per gene and disease, naming the gene",
            identity=("anchor_key",),
        ),
    )

    anchor_key = computed_field(
        diseases.shape.gene_symbol.alter_rows().drop_null()
        .append("::")
        .append(diseases.shape.disease_id.alter_rows().drop_null()),
        meaning=Omitted,
    )
    symbol = computed_field(
        value_expression("HGNC:").append(
            diseases.shape.gene_symbol.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )
    namespace = computed_field(value_expression("HGNC"), meaning=Omitted)


class PhobiusProteinRows(Stage(topology)):
    options = StageOptions(
        name="phobius_protein_rows",
        definition=Definition(
            grain="one row per protein the predictor states, naming the protein",
            identity=("anchor_key",),
        ),
    )

    anchor_key = computed_field(
        topology.shape.uniprot_ac.alter_rows().drop_null(), meaning=Omitted
    )
    symbol = computed_field(
        value_expression("UNIPROT:").append(
            topology.shape.uniprot_ac.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )
    namespace = computed_field(value_expression("UNIPROT"), meaning=Omitted)


class SlcGeneRows(Stage(carriers)):
    options = StageOptions(
        name="slc_gene_rows",
        definition=Definition(
            grain="one row per carrier and substrate, naming the carrier",
            identity=("anchor_key",),
        ),
    )

    anchor_key = computed_field(
        carriers.shape.hgnc_symbol.alter_rows().drop_null()
        .append("::")
        .append(carriers.shape.chebi_id.alter_rows().drop_null()),
        meaning=Omitted,
    )
    symbol = computed_field(
        value_expression("HGNC:").append(
            carriers.shape.hgnc_symbol.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )
    namespace = computed_field(value_expression("HGNC"), meaning=Omitted)


class PanglaodbGeneRows(Stage(markers)):
    options = StageOptions(
        name="panglaodb_gene_rows",
        definition=Definition(
            grain="one row per marker, naming the gene",
            identity=("anchor_key",),
        ),
    )

    anchor_key = computed_field(
        markers.shape.official_gene_symbol.alter_rows().drop_null()
        .append("::")
        .append(markers.shape.cell_type.alter_rows().drop_null()),
        meaning=Omitted,
    )
    symbol = computed_field(
        value_expression("HGNC:").append(
            markers.shape.official_gene_symbol.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )
    namespace = computed_field(value_expression("HGNC"), meaning=Omitted)


class HumanCellMapGeneRows(Stage(localizations)):
    options = StageOptions(
        name="humancellmap_gene_rows",
        definition=Definition(
            grain="one row per prey protein, naming the gene",
            identity=("anchor_key",),
        ),
    )

    anchor_key = computed_field(
        localizations.shape.symbol.alter_rows().drop_null(), meaning=Omitted
    )
    symbol = computed_field(
        value_expression("HGNC:").append(
            localizations.shape.symbol.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )
    namespace = computed_field(value_expression("HGNC"), meaning=Omitted)


class MatrisomeGeneRows(Stage(matrix_genes)):
    options = StageOptions(
        name="matrisome_gene_rows",
        definition=Definition(
            grain="one row per matrisome gene, naming the gene",
            identity=("anchor_key",),
        ),
    )

    anchor_key = computed_field(
        matrix_genes.shape.gene_symbol.alter_rows().drop_null(), meaning=Omitted
    )
    symbol = computed_field(
        value_expression("HGNC:").append(
            matrix_genes.shape.gene_symbol.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )
    namespace = computed_field(value_expression("HGNC"), meaning=Omitted)


class KinomeGeneRows(Stage(kinases)):
    options = StageOptions(
        name="kinome_gene_rows",
        definition=Definition(
            grain="one row per kinase, naming the gene",
            identity=("anchor_key",),
        ),
    )

    anchor_key = computed_field(
        kinases.shape.name.alter_rows().drop_null(), meaning=Omitted
    )
    symbol = computed_field(
        value_expression("HGNC:").append(
            kinases.shape.name.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )
    namespace = computed_field(value_expression("HGNC"), meaning=Omitted)


class Almen2009ProteinRows(Stage(classes)):
    options = StageOptions(
        name="almen2009_protein_rows",
        definition=Definition(
            grain="one row per protein the resource classifies, naming the protein",
            identity=("anchor_key",),
        ),
    )

    anchor_key = computed_field(
        classes.shape.ipi_accession.alter_rows().drop_null(), meaning=Omitted
    )
    symbol = computed_field(
        value_expression("IPI:").append(
            classes.shape.ipi_accession.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )
    namespace = computed_field(value_expression("IPI"), meaning=Omitted)


class IntogenGeneRows(Stage(driver_genes)):
    options = StageOptions(
        name="intogen_gene_rows",
        definition=Definition(
            grain="one row per gene and cancer type, naming the gene",
            identity=("anchor_key",),
        ),
    )

    anchor_key = computed_field(
        driver_genes.shape.symbol.alter_rows().drop_null()
        .append("::")
        .append(driver_genes.shape.cancer_type.default_to(""))
        .append("::")
        .append(driver_genes.shape.role.default_to("")),
        meaning=Omitted,
    )
    symbol = computed_field(
        value_expression("HGNC:").append(
            driver_genes.shape.symbol.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )
    namespace = computed_field(value_expression("HGNC"), meaning=Omitted)


class AdrecsDrugRows(Stage(adverse_drugs)):
    options = StageOptions(
        name="adrecs_drug_rows",
        definition=Definition(
            grain="one row per drug and reaction, naming the drug",
            identity=("anchor_key",),
        ),
    )

    anchor_key = computed_field(
        adverse_drugs.shape.drug_id.alter_rows().drop_null()
        .append("::")
        .append(adverse_drugs.shape.adr_id.alter_rows().drop_null()),
        meaning=Omitted,
    )
    symbol = computed_field(
        value_expression("BADD:").append(
            adverse_drugs.shape.drug_id.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )
    namespace = computed_field(value_expression("BADD"), meaning=Omitted)


class Li2012SubstrateRows(Stage(predicted_sites)):
    options = StageOptions(
        name="li2012_substrate_rows",
        definition=Definition(
            grain="one row per substrate, position and writer, naming the substrate",
            identity=("anchor_key",),
        ),
    )

    anchor_key = computed_field(
        predicted_sites.shape.substrate.append("::")
        .append(predicted_sites.shape.position)
        .append("::")
        .append(predicted_sites.shape.writer),
        meaning=Omitted,
    )
    symbol = computed_field(
        value_expression("UNIPROT:").append(predicted_sites.shape.substrate),
        meaning=Omitted,
    )
    namespace = computed_field(value_expression("UNIPROT"), meaning=Omitted)


class GutmgeneGeneRows(Stage(microbe_effects)):
    options = StageOptions(
        name="gutmgene_gene_rows",
        definition=Definition(
            grain="one row per recorded microbe effect, naming the host gene",
            identity=("anchor_key",),
        ),
    )

    anchor_key = computed_field(
        microbe_effects.shape.gene_id.append("::")
        .append(microbe_effects.shape.gut_microbiota)
        .append("::")
        .append(microbe_effects.shape.alteration)
        .append("::")
        .append(microbe_effects.shape.pmid),
        meaning=Omitted,
    )
    symbol = computed_field(
        value_expression("ENTREZ:").append(microbe_effects.shape.gene_id),
        meaning=Omitted,
    )
    namespace = computed_field(value_expression("ENTREZ"), meaning=Omitted)


class Zhong2015GeneRows(Stage(cancer_molecules)):
    options = StageOptions(
        name="zhong2015_gene_rows",
        definition=Definition(
            grain="one row per classified gene and class, naming the gene",
            identity=("anchor_key",),
        ),
    )

    anchor_key = computed_field(
        cancer_molecules.shape.symbol.append("::").append(
            cancer_molecules.shape.cam_type
        ),
        meaning=Omitted,
    )
    symbol = computed_field(
        value_expression("HGNC:").append(cancer_molecules.shape.symbol),
        meaning=Omitted,
    )
    namespace = computed_field(value_expression("HGNC"), meaning=Omitted)


class AllianceGeneRows(Stage(orthologs)):
    options = StageOptions(
        name="alliance_gene_rows",
        definition=Definition(
            grain="one row per ortholog pair, naming the human gene",
            identity=("anchor_key",),
        ),
    )

    anchor_key = computed_field(
        orthologs.shape.symbol.append("::")
        .append(orthologs.shape.ortholog)
        .append("::")
        .append(orthologs.shape.ortholog_species),
        meaning=Omitted,
    )
    symbol = computed_field(
        value_expression("HGNC:").append(orthologs.shape.symbol),
        meaning=Omitted,
    )
    namespace = computed_field(value_expression("HGNC"), meaning=Omitted)


class RheaProteinRows(Stage(reactions)):
    options = StageOptions(
        name="rhea_protein_rows",
        definition=Definition(
            grain="one row per reaction participant, naming the protein",
            identity=("anchor_key",),
        ),
    )

    anchor_key = computed_field(
        reactions.shape.uniprot_id.append("::")
        .append(reactions.shape.rhea_id)
        .append("::")
        .append(reactions.shape.direction),
        meaning=Omitted,
    )
    symbol = computed_field(
        value_expression("UNIPROT:").append(reactions.shape.uniprot_id),
        meaning=Omitted,
    )
    namespace = computed_field(value_expression("UNIPROT"), meaning=Omitted)


class CelltypistGeneRows(Stage(cell_types)):
    options = StageOptions(
        name="celltypist_gene_rows",
        definition=Definition(
            grain="one row per cell type and marker, naming the marker gene",
            identity=("anchor_key",),
        ),
    )

    anchor_key = computed_field(
        cell_types.shape.marker.append("::").append(cell_types.shape.cell_type),
        meaning=Omitted,
    )
    symbol = computed_field(
        value_expression("HGNC:").append(cell_types.shape.marker),
        meaning=Omitted,
    )
    namespace = computed_field(value_expression("HGNC"), meaning=Omitted)


class GuidetopharmaGeneRows(Stage(ligand_targets)):
    options = StageOptions(
        name="guidetopharma_gene_rows",
        definition=Definition(
            grain="one row per target, ligand and action, naming the target gene",
            identity=("anchor_key",),
        ),
    )

    anchor_key = computed_field(
        ligand_targets.shape.target_gene.append("::")
        .append(ligand_targets.shape.ligand)
        .append("::")
        .append(ligand_targets.shape.action),
        meaning=Omitted,
    )
    symbol = computed_field(
        value_expression("HGNC:").append(ligand_targets.shape.target_gene),
        meaning=Omitted,
    )
    namespace = computed_field(value_expression("HGNC"), meaning=Omitted)


class LambertGeneRows(Stage(transcription_factors)):
    options = StageOptions(
        name="lambert_gene_rows",
        definition=Definition(
            grain="one row per assessed gene and domain, naming the gene",
            identity=("anchor_key",),
        ),
    )

    anchor_key = computed_field(
        transcription_factors.shape.name.append("::").append(
            transcription_factors.shape.dbd
        ),
        meaning=Omitted,
    )
    symbol = computed_field(
        value_expression("HGNC:").append(transcription_factors.shape.name),
        meaning=Omitted,
    )
    namespace = computed_field(value_expression("HGNC"), meaning=Omitted)


class LncdiseaseGeneRows(Stage(rna_associations)):
    options = StageOptions(
        name="lncdisease_gene_rows",
        definition=Definition(
            grain="one row per RNA association, naming the gene",
            identity=("anchor_key",),
        ),
    )

    anchor_key = computed_field(
        rna_associations.shape.gene.append("::")
        .append(rna_associations.shape.lncrna)
        .append("::")
        .append(rna_associations.shape.interaction_type),
        meaning=Omitted,
    )
    symbol = computed_field(
        value_expression("HGNC:").append(rna_associations.shape.gene),
        meaning=Omitted,
    )
    namespace = computed_field(value_expression("HGNC"), meaning=Omitted)


class UniprotProteinRows(Stage(enzyme_classes)):
    options = StageOptions(
        name="uniprot_protein_rows",
        definition=Definition(
            grain="one row per entry and class, naming the protein",
            identity=("anchor_key",),
        ),
    )

    anchor_key = computed_field(
        enzyme_classes.shape.entry.append("::").append(
            enzyme_classes.shape.ec_number
        ),
        meaning=Omitted,
    )
    symbol = computed_field(
        value_expression("UNIPROT:").append(enzyme_classes.shape.entry),
        meaning=Omitted,
    )
    namespace = computed_field(value_expression("UNIPROT"), meaning=Omitted)


class Hormone2cellGeneRows(Stage(endocrine_genes)):
    options = StageOptions(
        name="hormone2cell_gene_rows",
        definition=Definition(
            grain="one row per endocrine gene and category, naming the gene",
            identity=("anchor_key",),
        ),
    )

    anchor_key = computed_field(
        endocrine_genes.shape.gene.append("::").append(
            endocrine_genes.shape.category
        ),
        meaning=Omitted,
    )
    symbol = computed_field(
        value_expression("HGNC:").append(endocrine_genes.shape.gene),
        meaning=Omitted,
    )
    namespace = computed_field(value_expression("HGNC"), meaning=Omitted)


class OregannoGeneRows(Stage(regulatory_elements)):
    options = StageOptions(
        name="oreganno_gene_rows",
        definition=Definition(
            grain="one row per regulatory element, naming the gene",
            identity=("anchor_key",),
        ),
    )

    anchor_key = computed_field(
        regulatory_elements.shape.gene.append("::")
        .append(regulatory_elements.shape.element_type)
        .append("::")
        .append(regulatory_elements.shape.pmid),
        meaning=Omitted,
    )
    symbol = computed_field(
        value_expression("HGNC:").append(regulatory_elements.shape.gene),
        meaning=Omitted,
    )
    namespace = computed_field(value_expression("HGNC"), meaning=Omitted)


class LocateProteinRows(Stage(localizations)):
    options = StageOptions(
        name="locate_protein_rows",
        definition=Definition(
            grain="one row per protein and location, naming the protein",
            identity=("anchor_key",),
        ),
    )

    anchor_key = computed_field(
        locate_locations.shape.accn.append("::").append(
            locate_locations.shape.location
        ),
        meaning=Omitted,
    )
    symbol = computed_field(
        value_expression("UNIPROT:").append(locate_locations.shape.accn),
        meaning=Omitted,
    )
    namespace = computed_field(value_expression("UNIPROT"), meaning=Omitted)


class KinclassGeneRows(Stage(kinase_classes)):
    options = StageOptions(
        name="kinclass_gene_rows",
        definition=Definition(
            grain="one row per kinase classification, naming the kinase",
            identity=("anchor_key",),
        ),
    )

    anchor_key = computed_field(
        kinase_classes.shape.name.append("::")
        .append(kinase_classes.shape.group)
        .append("::")
        .append(kinase_classes.shape.family),
        meaning=Omitted,
    )
    symbol = computed_field(
        value_expression("HGNC:").append(kinase_classes.shape.name),
        meaning=Omitted,
    )
    namespace = computed_field(value_expression("HGNC"), meaning=Omitted)


class CompartmentsGeneRows(Stage(localizations_integrated)):
    options = StageOptions(
        name="compartments_gene_rows",
        definition=Definition(
            grain="one row per protein and component, naming the protein",
            identity=("anchor_key",),
        ),
    )

    anchor_key = computed_field(
        localizations_integrated.shape.symbol.alter_rows()
        .drop_null()
        .append("::")
        .append(localizations_integrated.shape.go_id.alter_rows().drop_null()),
        meaning=Omitted,
    )
    symbol = computed_field(
        value_expression("HGNC:").append(
            localizations_integrated.shape.symbol.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )
    namespace = computed_field(value_expression("HGNC"), meaning=Omitted)


class GpcrdbGeneRows(Stage(receptors)):
    options = StageOptions(
        name="gpcrdb_gene_rows",
        definition=Definition(
            grain="one row per receptor, naming the protein",
            identity=("anchor_key",),
        ),
    )

    anchor_key = computed_field(
        receptors.shape.uniprot.alter_rows()
        .drop_null()
        .append("::")
        .append(receptors.shape.family_id.alter_rows().drop_null()),
        meaning=Omitted,
    )
    symbol = computed_field(
        value_expression("UNIPROT:").append(
            receptors.shape.uniprot.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )
    namespace = computed_field(value_expression("UNIPROT"), meaning=Omitted)


class HpmriGeneRows(Stage(receptome)):
    options = StageOptions(
        name="hpmri_gene_rows",
        definition=Definition(
            grain="one row per receptor gene, naming the gene",
            identity=("anchor_key",),
        ),
    )

    anchor_key = computed_field(
        receptome.shape.entrez.alter_rows()
        .drop_null()
        .append("::")
        .append(receptome.shape.family.default_to("")),
        meaning=Omitted,
    )
    symbol = computed_field(
        value_expression("ENTREZ:").append(
            receptome.shape.entrez.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )
    namespace = computed_field(value_expression("ENTREZ"), meaning=Omitted)


class TopdbProteinRows(Stage(topologies)):
    options = StageOptions(
        name="topdb_protein_rows",
        definition=Definition(
            grain="one row per entry, naming the protein",
            identity=("anchor_key",),
        ),
    )

    anchor_key = computed_field(topologies.shape.ID.alter_rows().drop_null(), meaning=Omitted)
    symbol = computed_field(
        value_expression("UNIPROT_ENTRY:").append(
            topologies.shape.ID.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )
    namespace = computed_field(value_expression("UNIPROT_ENTRY"), meaning=Omitted)


class ProgenyGeneRows(Stage(pathway_weights)):
    options = StageOptions(
        name="progeny_gene_rows",
        definition=Definition(
            grain="one row per gene and pathway, naming the gene",
            identity=("anchor_key",),
        ),
    )

    anchor_key = computed_field(
        pathway_weights.shape.gene.alter_rows()
        .drop_null()
        .append("::")
        .append(pathway_weights.shape.pathway.alter_rows().drop_null()),
        meaning=Omitted,
    )
    symbol = computed_field(
        value_expression("HGNC:").append(
            pathway_weights.shape.gene.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )
    namespace = computed_field(value_expression("HGNC"), meaning=Omitted)


class LncrnadbGeneRows(Stage(rna_components)):
    options = StageOptions(
        name="lncrnadb_gene_rows",
        definition=Definition(
            grain="one row per RNA and component, naming the RNA",
            identity=("anchor_key",),
        ),
    )

    anchor_key = computed_field(
        rna_components.shape.lncrna.append("::")
        .append(rna_components.shape.component)
        .append("::")
        .append(rna_components.shape.pubmed),
        meaning=Omitted,
    )
    symbol = computed_field(
        value_expression("HGNC:").append(rna_components.shape.lncrna),
        meaning=Omitted,
    )
    namespace = computed_field(value_expression("HGNC"), meaning=Omitted)


class KirouacSelfRenewalGeneRows(Stage(self_renewal_genes)):
    options = StageOptions(
        name="kirouac_selfrenewal_gene_rows",
        definition=Definition(
            grain="one row per gene the screen states, naming the gene",
            identity=("anchor_key",),
        ),
    )

    anchor_key = computed_field(
        self_renewal_genes.shape.symbol.alter_rows().drop_null(), meaning=Omitted
    )
    symbol = computed_field(
        value_expression("HGNC:").append(
            self_renewal_genes.shape.symbol.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )
    namespace = computed_field(value_expression("HGNC"), meaning=Omitted)


class KirouacSecretedGeneRows(Stage(secreted_genes)):
    options = StageOptions(
        name="kirouac_secreted_gene_rows",
        definition=Definition(
            grain="one row per gene the screen states, naming the gene",
            identity=("anchor_key",),
        ),
    )

    anchor_key = computed_field(
        secreted_genes.shape.gene.alter_rows().drop_null(), meaning=Omitted
    )
    symbol = computed_field(
        value_expression("HGNC:").append(
            secreted_genes.shape.gene.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )
    namespace = computed_field(value_expression("HGNC"), meaning=Omitted)


class MacdbCompoundRows(Stage(compound_groups)):
    options = StageOptions(
        name="macdb_compound_rows",
        definition=Definition(
            grain="one row per compound and group, naming the compound",
            identity=("anchor_key",),
        ),
    )

    anchor_key = computed_field(
        compound_groups.shape.pubchem_cid.append("::").append(
            compound_groups.shape.group
        ),
        meaning=Omitted,
    )
    symbol = computed_field(
        value_expression("PUBCHEM:").append(compound_groups.shape.pubchem_cid),
        meaning=Omitted,
    )
    namespace = computed_field(value_expression("PUBCHEM"), meaning=Omitted)
