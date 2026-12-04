"""Emit identity links from rows that state two systems at once.

A source that names the same molecule in two systems states the cross-reference
itself, so the link needs no other table and no join: the row is the evidence.
Each stage reads one such source and emits its pair on the shared shape.
"""

from typing import cast

from ekatlas import (
    Definition,
    Nullable,
    Omitted,
    Selection,
    Stage,
    StageOptions,
    all_of,
    computed_field,
    value_expression,
)

from project.relation.source.disgenet.gene_disease import DisgenetAssociations
from project.relation.source.hiii14.interactions import Hiii14Interactions
from project.expression.regex_capture import regex_capture
from project.expression.upper import upper
from project.relation.source.hsn.signalling import HsnSignalling
from project.relation.source.bindingdb.polymers import BindingDbPolymers
from project.relation.source.chembl_targets.targets import ChemblTargetRows
from project.relation.source.dip.interactions import DipInteractions
from project.relation.source.adhesome_components.components import (
    AdhesomeComponentRows,
)
from project.relation.derived.humsavar_variants.relation import (
    HumsavarVariants,
)
from project.relation.source.intact.interactions import IntactInteractions
from project.relation.source.uniprot_gene_ids.rows import GeneIdRows
from project.relation.source.uniprot_gene_names.rows import GeneNameRows
from project.relation.source.matrixdb.interactions import MatrixDbInteractions
from project.relation.source.htri.regulations import HtriRegulations
from project.relation.source.drugcentral.interactions import DrugCentralInteractions
from project.relation.source.ramp.identifiers import RampIdentifiers
from project.relation.source.ipi.mapping import IpiMapping
from project.relation.source.gene2ensembl.mapping import Gene2EnsemblMapping
from project.relation.source.adrecs.drug_information import (
    AdrecsDrugInformationRows,
)
from project.relation.source.refmet.metabolites import RefmetMetabolites
from project.relation.source.signor.actions import SignorActions
from project.relation.source.spike.genes import SpikeGeneRows
from project.relation.source.uniprot_sec.rows import UniprotSecondaryRows
from project.relation.source.phenol_explorer.compounds import PhenolCompoundRows
from project.relation.source.lipidmaps.lipids import LipidmapsRows
from project.relation.source.pubchem.preferred import PubchemPreferredRows
from project.relation.source.unichem.cross_references import UnichemCrossReferences
from project.relation.source.hsm.metabolites import HsmMetabolites
from project.relation.source.hmdb.metabolites import HmdbMetabolites
from project.relation.source.swissprot_full.cross_references import (
    SwissprotCrossReferences,
)
from project.relation.source.recon3d.genes import Recon3dGenes
from project.relation.source.imm1415.genes import Imm1415Genes
from project.relation.source.metanetx.cross_references import (
    MetanetxCrossReferences,
)


diseases = DisgenetAssociations.row_source()
drugs = DrugCentralInteractions.row_source()
actions = SignorActions.row_source()
signalling = HsnSignalling.row_source()
screened = Hiii14Interactions.row_source()
regulated = HtriRegulations.row_source()
matrix = MatrixDbInteractions.row_source()
physical = IntactInteractions.row_source()
names = GeneNameRows.row_source()
genes = GeneIdRows.row_source()
curated_pairs = DipInteractions.row_source()
spike_genes = SpikeGeneRows.row_source()
chembl_targets = ChemblTargetRows.row_source()
ramp_identifiers = RampIdentifiers.row_source()
refmet = RefmetMetabolites.row_source()
ipi_rows = IpiMapping.row_source()
ensembl_map = Gene2EnsemblMapping.row_source()
drug_info = AdrecsDrugInformationRows.row_source()
components = AdhesomeComponentRows.row_source()
variants = HumsavarVariants.row_source()
polymer_rows = BindingDbPolymers.row_source()
secondary_accessions = UniprotSecondaryRows.row_source()
phenol_compounds = PhenolCompoundRows.row_source().where(
    lambda row: all_of(
        row.chebi_id.default_to("").equals("").not_(),
        row.pubchem_compound_id.default_to("").equals("").not_(),
    )
)
lipids = LipidmapsRows.row_source()
lipids_chebi = lipids.where(
    lambda row: row.chebi_id.default_to("").equals("").not_()
)
lipids_pubchem = lipids.where(
    lambda row: row.pubchem_cid.default_to("").equals("").not_()
)
lipids_inchikey = lipids.where(
    lambda row: row.inchi_key.default_to("").equals("").not_()
)
pubchem_preferred = PubchemPreferredRows.row_source()
unichem_cross_references = UnichemCrossReferences.row_source()
hsm_metabolites = HsmMetabolites.row_source()
hsm_chebi = hsm_metabolites.where(
    lambda row: row.chebi.default_to("").equals("").not_()
)
hsm_kegg = hsm_metabolites.where(
    lambda row: row.kegg.default_to("").equals("").not_()
)
hsm_pubchem = hsm_metabolites.where(
    lambda row: row.pubchem.default_to("").equals("").not_()
)
hsm_inchikey = hsm_metabolites.where(
    lambda row: row.inchikey.default_to("").equals("").not_()
)
hsm_drugbank = hsm_metabolites.where(
    lambda row: row.drugbank.default_to("").equals("").not_()
)
hmdb_metabolites = HmdbMetabolites.row_source()
hmdb_chebi = hmdb_metabolites.where(
    lambda row: row.chebi.default_to("").equals("").not_()
)
hmdb_kegg = hmdb_metabolites.where(
    lambda row: row.kegg.default_to("").equals("").not_()
)
hmdb_pubchem = hmdb_metabolites.where(
    lambda row: row.pubchem.default_to("").equals("").not_()
)
hmdb_inchikey = hmdb_metabolites.where(
    lambda row: row.inchikey.default_to("").equals("").not_()
)
hmdb_drugbank = hmdb_metabolites.where(
    lambda row: row.drugbank.default_to("").equals("").not_()
)
swissprot_rows = SwissprotCrossReferences.row_source()
swissprot_entrez = swissprot_rows.where(
    lambda row: row.system.default_to("").equals("GeneID")
)
swissprot_refseq = swissprot_rows.where(
    lambda row: row.system.default_to("").equals("RefSeq")
)
swissprot_name = swissprot_rows.where(
    lambda row: row.system.default_to("").equals("ID")
)
recon3d_genes = Recon3dGenes.row_source()
imm1415_genes = Imm1415Genes.row_source()
metanetx = MetanetxCrossReferences.row_source()


class EntrezToSymbolRows(Stage(diseases)):
    options = StageOptions(
        name="entrez_to_symbol_rows",
        definition=Definition(
            grain="one row per gene identifier and the symbol it is stated with",
            identity=("link_key",),
        ),
    )

    link_key = computed_field(
        diseases.shape.geneid.alter_rows()
        .drop_null()
        .append("::")
        .append(diseases.shape.genesymbol.alter_rows().drop_null()),
        meaning=Omitted,
    )
    source_symbol = computed_field(
        value_expression("ENTREZ:").append(diseases.shape.geneid.alter_rows().drop_null()),
        meaning=Omitted,
    )
    canonical_symbol = computed_field(
        value_expression("HGNC:").append(
            diseases.shape.genesymbol.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )


class SymbolToAccessionRows(Stage(drugs)):
    options = StageOptions(
        name="symbol_to_accession_rows",
        definition=Definition(
            grain="one row per gene symbol and the accession it is stated with",
            identity=("link_key",),
        ),
    )

    link_key = computed_field(
        drugs.shape.gene.alter_rows()
        .drop_null()
        .append("::")
        .append(drugs.shape.accession.alter_rows().drop_null()),
        meaning=Omitted,
    )
    source_symbol = computed_field(
        value_expression("HGNC:").append(drugs.shape.gene.alter_rows().drop_null()),
        meaning=Omitted,
    )
    canonical_symbol = computed_field(
        value_expression("UNIPROT:").append(
            drugs.shape.accession.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )


class ActionSymbolToAccessionRows(Stage(
    actions.where(lambda row: row.databasea.default_to("").equals("UNIPROT"))
)):
    options = StageOptions(
        name="action_symbol_to_accession_rows",
        definition=Definition(
            grain="one row per molecule name and the accession stated beside it",
            identity=("link_key",),
        ),
    )

    link_key = computed_field(
        actions.shape.entitya.alter_rows()
        .drop_null()
        .append("::")
        .append(actions.shape.ida.alter_rows().drop_null()),
        meaning=Omitted,
    )
    source_symbol = computed_field(
        value_expression("HGNC:").append(actions.shape.entitya.alter_rows().drop_null()),
        meaning=Omitted,
    )
    canonical_symbol = computed_field(
        value_expression("UNIPROT:").append(actions.shape.ida.alter_rows().drop_null()),
        meaning=Omitted,
    )


class NetworkIdentifierToSymbolRows(Stage(signalling)):
    options = StageOptions(
        name="network_identifier_to_symbol_rows",
        definition=Definition(
            grain="one row per gene identifier and the symbol it is stated with",
            identity=("link_key",),
        ),
    )

    link_key = computed_field(
        signalling.shape.entrez_a.alter_rows()
        .drop_null()
        .append("::")
        .append(signalling.shape.sym_a.alter_rows().drop_null()),
        meaning=Omitted,
    )
    source_symbol = computed_field(
        value_expression("ENTREZ:").append(signalling.shape.entrez_a.alter_rows().drop_null()),
        meaning=Omitted,
    )
    canonical_symbol = computed_field(
        value_expression("HGNC:").append(signalling.shape.sym_a.alter_rows().drop_null()),
        meaning=Omitted,
    )


class ScreenIdentifierToSymbolRows(Stage(screened)):
    options = StageOptions(
        name="screen_identifier_to_symbol_rows",
        definition=Definition(
            grain="one row per screen participant's identifier and its symbol",
            identity=("link_key",),
        ),
    )

    link_key = computed_field(
        screened.shape.entrez_gene_ida.alter_rows()
        .drop_null()
        .append("::")
        .append(screened.shape.gene_symbol_a.alter_rows().drop_null()),
        meaning=Omitted,
    )
    source_symbol = computed_field(
        value_expression("ENTREZ:").append(
            screened.shape.entrez_gene_ida.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )
    canonical_symbol = computed_field(
        value_expression("HGNC:").append(
            screened.shape.gene_symbol_a.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )


class ScreenPartnerIdentifierToSymbolRows(Stage(screened)):
    options = StageOptions(
        name="screen_partner_identifier_to_symbol_rows",
        definition=Definition(
            grain="one row per screen partner's identifier and its symbol",
            identity=("link_key",),
        ),
    )

    link_key = computed_field(
        screened.shape.entrez_gene_idb.alter_rows()
        .drop_null()
        .append("::")
        .append(screened.shape.gene_symbol_b.alter_rows().drop_null()),
        meaning=Omitted,
    )
    source_symbol = computed_field(
        value_expression("ENTREZ:").append(
            screened.shape.entrez_gene_idb.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )
    canonical_symbol = computed_field(
        value_expression("HGNC:").append(
            screened.shape.gene_symbol_b.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )


class RegulatorIdentifierToSymbolRows(Stage(regulated)):
    options = StageOptions(
        name="regulator_identifier_to_symbol_rows",
        definition=Definition(
            grain="one row per regulator's identifier and the symbol it is stated with",
            identity=("link_key",),
        ),
    )

    link_key = computed_field(
        regulated.shape.geneid_tf.alter_rows()
        .drop_null()
        .append("::")
        .append(regulated.shape.symbol_tf.alter_rows().drop_null()),
        meaning=Omitted,
    )
    source_symbol = computed_field(
        value_expression("ENTREZ:").append(
            regulated.shape.geneid_tf.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )
    canonical_symbol = computed_field(
        value_expression("HGNC:").append(
            regulated.shape.symbol_tf.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )


class RegulatedIdentifierToSymbolRows(Stage(regulated)):
    options = StageOptions(
        name="regulated_identifier_to_symbol_rows",
        definition=Definition(
            grain="one row per target's identifier and the symbol it is stated with",
            identity=("link_key",),
        ),
    )

    link_key = computed_field(
        regulated.shape.geneid_tg.alter_rows()
        .drop_null()
        .append("::")
        .append(regulated.shape.symbol_tg.alter_rows().drop_null()),
        meaning=Omitted,
    )
    source_symbol = computed_field(
        value_expression("ENTREZ:").append(
            regulated.shape.geneid_tg.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )
    canonical_symbol = computed_field(
        value_expression("HGNC:").append(
            regulated.shape.symbol_tg.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )


_MATRIX_TAXID = value_expression(r"^taxid:([0-9]+)")
_MATRIX_UNIPROT = value_expression(r'^uniprotkb:([^"|()]+)')
_MATRIX_GENE = value_expression(r'uniprotkb:"?([^"()]+)"?\(gene name\)')


def _matrix_human(taxid):
    return regex_capture(taxid.default_to(""), _MATRIX_TAXID).equals("9606")


def _matrix_symbol(alias):
    return regex_capture(alias.default_to(""), _MATRIX_GENE)


def _matrix_accession(identifier):
    return regex_capture(identifier.default_to(""), _MATRIX_UNIPROT)


class MatrixSymbolToAccessionRows(Stage(matrix)):
    options = StageOptions(
        name="matrix_symbol_to_accession_rows",
        definition=Definition(
            grain="one row per matrix participant's symbol and accession",
            identity=("link_key",),
        ),
    )

    # A row whose alias states no gene name, or whose identifier is not an
    # accession, supplies no link: the key's own value decides the drop.
    link_key = computed_field(
        _matrix_accession(matrix.shape.id_s_interactor_a)
        .append("::")
        .append(_matrix_symbol(matrix.shape.alias_es_interactor_a))
        .alter_rows()
        .drop_if(
            lambda key: cast(Selection[str], key)
            .before_separator("::")
            .equals("")
            .not_()
            .and_(cast(Selection[str], key).after_separator("::").equals("").not_())
        ),
        meaning=Omitted,
    )
    source_symbol = computed_field(
        value_expression("HGNC:").append(
            upper(_matrix_symbol(matrix.shape.alias_es_interactor_a))
        ),
        meaning=Omitted,
    )
    canonical_symbol = computed_field(
        value_expression("UNIPROT:").append(
            _matrix_accession(matrix.shape.id_s_interactor_a)
        ),
        meaning=Omitted,
    )


class MatrixPartnerSymbolToAccessionRows(Stage(matrix)):
    options = StageOptions(
        name="matrix_partner_symbol_to_accession_rows",
        definition=Definition(
            grain="one row per matrix partner's symbol and accession",
            identity=("link_key",),
        ),
    )

    link_key = computed_field(
        _matrix_accession(matrix.shape.id_s_interactor_b)
        .append("::")
        .append(_matrix_symbol(matrix.shape.alias_es_interactor_b))
        .alter_rows()
        .drop_if(
            lambda key: cast(Selection[str], key)
            .before_separator("::")
            .equals("")
            .not_()
            .and_(cast(Selection[str], key).after_separator("::").equals("").not_())
        ),
        meaning=Omitted,
    )
    source_symbol = computed_field(
        value_expression("HGNC:").append(
            upper(_matrix_symbol(matrix.shape.alias_es_interactor_b))
        ),
        meaning=Omitted,
    )
    canonical_symbol = computed_field(
        value_expression("UNIPROT:").append(
            _matrix_accession(matrix.shape.id_s_interactor_b)
        ),
        meaning=Omitted,
    )


_PHYSICAL_UNIPROT = value_expression(r'^uniprotkb:([^"|()]+)')
_PHYSICAL_GENE = value_expression(r'uniprotkb:"?([^"()]+)"?\(gene name\)')


def _physical_symbol(alias):
    return regex_capture(alias.default_to(""), _PHYSICAL_GENE)


def _physical_accession(identifier):
    return regex_capture(identifier.default_to(""), _PHYSICAL_UNIPROT)


class IntactSymbolToAccessionRows(Stage(physical)):
    options = StageOptions(
        name="intact_symbol_to_accession_rows",
        definition=Definition(
            grain="one row per interaction record's first participant symbol and accession",
            identity=("link_key",),
        ),
    )

    link_key = computed_field(
        _physical_accession(physical.shape.id_s_interactor_a)
        .append("::")
        .append(_physical_symbol(physical.shape.alias_es_interactor_a))
        .alter_rows()
        .drop_if(
            lambda key: cast(Selection[str], key)
            .before_separator("::")
            .equals("")
            .not_()
            .and_(cast(Selection[str], key).after_separator("::").equals("").not_())
        ),
        meaning=Omitted,
    )
    source_symbol = computed_field(
        value_expression("HGNC:").append(
            upper(_physical_symbol(physical.shape.alias_es_interactor_a))
        ),
        meaning=Omitted,
    )
    canonical_symbol = computed_field(
        value_expression("UNIPROT:").append(
            _physical_accession(physical.shape.id_s_interactor_a)
        ),
        meaning=Omitted,
    )


class IntactPartnerSymbolToAccessionRows(Stage(physical)):
    options = StageOptions(
        name="intact_partner_symbol_to_accession_rows",
        definition=Definition(
            grain="one row per interaction record's second participant symbol and accession",
            identity=("link_key",),
        ),
    )

    link_key = computed_field(
        _physical_accession(physical.shape.id_s_interactor_b)
        .append("::")
        .append(_physical_symbol(physical.shape.alias_es_interactor_b))
        .alter_rows()
        .drop_if(
            lambda key: cast(Selection[str], key)
            .before_separator("::")
            .equals("")
            .not_()
            .and_(cast(Selection[str], key).after_separator("::").equals("").not_())
        ),
        meaning=Omitted,
    )
    source_symbol = computed_field(
        value_expression("HGNC:").append(
            upper(_physical_symbol(physical.shape.alias_es_interactor_b))
        ),
        meaning=Omitted,
    )
    canonical_symbol = computed_field(
        value_expression("UNIPROT:").append(
            _physical_accession(physical.shape.id_s_interactor_b)
        ),
        meaning=Omitted,
    )


_DIP_ID = value_expression(r"^DIP-([^|]+)")
_DIP_ACCESSION = value_expression(r"uniprotkb:([A-Za-z0-9-]+)")


def _dip_identifier(identifier):
    return regex_capture(identifier.default_to(""), _DIP_ID)


def _dip_accession_of(identifier):
    return regex_capture(identifier.default_to(""), _DIP_ACCESSION)


class DipIdentifierToAccessionRows(Stage(curated_pairs)):
    options = StageOptions(
        name="dip_identifier_to_accession_rows",
        definition=Definition(
            grain="one row per first participant's resource identifier and accession",
            identity=("link_key",),
        ),
    )

    link_key = computed_field(
        _dip_identifier(curated_pairs.shape.id_interactor_a)
        .append("::")
        .append(_dip_accession_of(curated_pairs.shape.id_interactor_a))
        .alter_rows()
        .drop_if(
            lambda key: cast(Selection[str], key)
            .before_separator("::")
            .equals("")
            .not_()
            .and_(cast(Selection[str], key).after_separator("::").equals("").not_())
        ),
        meaning=Omitted,
    )
    source_symbol = computed_field(
        value_expression("DIP:").append(
            _dip_identifier(curated_pairs.shape.id_interactor_a)
        ),
        meaning=Omitted,
    )
    canonical_symbol = computed_field(
        value_expression("UNIPROT:").append(
            _dip_accession_of(curated_pairs.shape.id_interactor_a)
        ),
        meaning=Omitted,
    )


class DipPartnerIdentifierToAccessionRows(Stage(curated_pairs)):
    options = StageOptions(
        name="dip_partner_identifier_to_accession_rows",
        definition=Definition(
            grain="one row per second participant's resource identifier and accession",
            identity=("link_key",),
        ),
    )

    link_key = computed_field(
        _dip_identifier(curated_pairs.shape.id_interactor_b)
        .append("::")
        .append(_dip_accession_of(curated_pairs.shape.id_interactor_b))
        .alter_rows()
        .drop_if(
            lambda key: cast(Selection[str], key)
            .before_separator("::")
            .equals("")
            .not_()
            .and_(cast(Selection[str], key).after_separator("::").equals("").not_())
        ),
        meaning=Omitted,
    )
    source_symbol = computed_field(
        value_expression("DIP:").append(
            _dip_identifier(curated_pairs.shape.id_interactor_b)
        ),
        meaning=Omitted,
    )
    canonical_symbol = computed_field(
        value_expression("UNIPROT:").append(
            _dip_accession_of(curated_pairs.shape.id_interactor_b)
        ),
        meaning=Omitted,
    )


class IdmapSymbolToAccessionRows(Stage(names)):
    options = StageOptions(
        name="idmap_symbol_to_accession_rows",
        definition=Definition(
            grain="one row per gene name and the accession the authority maps it to",
            identity=("link_key",),
        ),
    )

    link_key = computed_field(
        names.shape.accession.alter_rows()
        .drop_null()
        .append("::")
        .append(names.shape.gene_name.alter_rows().drop_null()),
        meaning=Omitted,
    )
    source_symbol = computed_field(
        value_expression("HGNC:").append(
            upper(names.shape.gene_name.alter_rows().drop_null())
        ),
        meaning=Omitted,
    )
    canonical_symbol = computed_field(
        value_expression("UNIPROT:").append(
            names.shape.accession.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )


class IdmapGeneToAccessionRows(Stage(genes)):
    options = StageOptions(
        name="idmap_gene_to_accession_rows",
        definition=Definition(
            grain="one row per gene identifier and the accession the authority maps it to",
            identity=("link_key",),
        ),
    )

    link_key = computed_field(
        genes.shape.accession.alter_rows()
        .drop_null()
        .append("::")
        .append(genes.shape.gene_id.alter_rows().drop_null()),
        meaning=Omitted,
    )
    source_symbol = computed_field(
        value_expression("ENTREZ:").append(
            genes.shape.gene_id.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )
    canonical_symbol = computed_field(
        value_expression("UNIPROT:").append(
            genes.shape.accession.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )


class BindingDbPolymerToAccessionRows(Stage(polymer_rows)):
    options = StageOptions(
        name="bindingdb_polymer_to_accession_rows",
        definition=Definition(
            grain="one row per polymer identifier and the accession it names",
            identity=("link_key",),
        ),
    )

    link_key = computed_field(
        polymer_rows.shape.polymerid.alter_rows()
        .drop_null()
        .append("::")
        .append(polymer_rows.shape.uniprot.alter_rows().drop_null()),
        meaning=Omitted,
    )
    source_symbol = computed_field(
        value_expression("BINDINGDB:").append(
            polymer_rows.shape.polymerid.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )
    canonical_symbol = computed_field(
        value_expression("UNIPROT:").append(
            polymer_rows.shape.uniprot.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )


class SpikeIdentifierToSymbolRows(Stage(spike_genes)):
    options = StageOptions(
        name="spike_identifier_to_symbol_rows",
        definition=Definition(
            grain="one row per gene identifier and the name stated with it",
            identity=("link_key",),
        ),
    )

    link_key = computed_field(
        spike_genes.shape.id.alter_rows().drop_null()
        .append("::")
        .append(spike_genes.shape.name.alter_rows().drop_null()),
        meaning=Omitted,
    )
    source_symbol = computed_field(
        value_expression("ENTREZ:").append(spike_genes.shape.id.alter_rows().drop_null()),
        meaning=Omitted,
    )
    canonical_symbol = computed_field(
        value_expression("HGNC:").append(
            upper(spike_genes.shape.name.alter_rows().drop_null())
        ),
        meaning=Omitted,
    )


class SpikeAccessionToIdentifierRows(Stage(spike_genes)):
    options = StageOptions(
        name="spike_accession_to_identifier_rows",
        definition=Definition(
            grain="one row per database accession and the gene identifier stated with it",
            identity=("link_key",),
        ),
    )

    link_key = computed_field(
        spike_genes.shape.spike_accession.alter_rows().drop_null()
        .append("::")
        .append(spike_genes.shape.id.alter_rows().drop_null()),
        meaning=Omitted,
    )
    source_symbol = computed_field(
        value_expression("SPIKE:").append(
            spike_genes.shape.spike_accession.alter_rows()
            .drop_null()
            .after_separator(":")
        ),
        meaning=Omitted,
    )
    canonical_symbol = computed_field(
        value_expression("ENTREZ:").append(spike_genes.shape.id.alter_rows().drop_null()),
        meaning=Omitted,
    )


class ChemblTargetToAccessionRows(Stage(chembl_targets)):
    options = StageOptions(
        name="chembl_target_to_accession_rows",
        definition=Definition(
            grain="one row per target identifier and the accession it names",
            identity=("link_key",),
        ),
    )

    link_key = computed_field(
        chembl_targets.shape.target.alter_rows().drop_null()
        .append("::")
        .append(chembl_targets.shape.accession.alter_rows().drop_null()),
        meaning=Omitted,
    )
    source_symbol = computed_field(
        value_expression("CHEMBL_TARGET:").append(
            chembl_targets.shape.target.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )
    canonical_symbol = computed_field(
        value_expression("UNIPROT:").append(
            chembl_targets.shape.accession.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )


class RampIdentifierToChemicalRows(Stage(ramp_identifiers)):
    options = StageOptions(
        name="ramp_identifier_to_chemical_rows",
        definition=Definition(
            grain="one row per metabolite and chemical identifier",
            identity=("link_key",),
        ),
    )

    link_key = computed_field(
        ramp_identifiers.shape.ramp_id.alter_rows().drop_null()
        .append("::")
        .append(ramp_identifiers.shape.identifier.alter_rows().drop_null()),
        meaning=Omitted,
    )
    source_symbol = computed_field(
        value_expression("RAMP:").append(
            ramp_identifiers.shape.ramp_id.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )
    canonical_symbol = computed_field(
        upper(ramp_identifiers.shape.identifier.alter_rows().drop_null()),
        meaning=Omitted,
    )


class AdhesomeGeneToSymbolRows(Stage(components)):
    options = StageOptions(
        name="adhesome_gene_to_symbol_rows",
        definition=Definition(
            grain="one row per gene identifier and the symbol it is stated with",
            identity=("link_key",),
        ),
    )

    link_key = computed_field(
        components.shape.gene_id.alter_rows().drop_null()
        .append("::")
        .append(components.shape.official_symbol.alter_rows().drop_null()),
        meaning=Omitted,
    )
    source_symbol = computed_field(
        value_expression("ENTREZ:").append(
            components.shape.gene_id.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )
    canonical_symbol = computed_field(
        value_expression("HGNC:").append(
            components.shape.official_symbol.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )


class AdhesomeSymbolToAccessionRows(Stage(components)):
    options = StageOptions(
        name="adhesome_symbol_to_accession_rows",
        definition=Definition(
            grain="one row per symbol and the accession it is stated with",
            identity=("link_key",),
        ),
    )

    link_key = computed_field(
        components.shape.official_symbol.alter_rows().drop_null()
        .append("::")
        .append(components.shape.swiss_prot_id.alter_rows().drop_null()),
        meaning=Omitted,
    )
    source_symbol = computed_field(
        value_expression("HGNC:").append(
            components.shape.official_symbol.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )
    canonical_symbol = computed_field(
        value_expression("UNIPROT:").append(
            components.shape.swiss_prot_id.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )


class HumsavarSymbolToAccessionRows(Stage(variants)):
    options = StageOptions(
        name="humsavar_symbol_to_accession_rows",
        definition=Definition(
            grain="one row per gene name and the accession it is stated with",
            identity=("link_key",),
        ),
    )

    link_key = computed_field(
        variants.shape.gene_name
        .append("::")
        .append(variants.shape.accession),
        meaning=Omitted,
    )
    source_symbol = computed_field(
        value_expression("HGNC:").append(
            variants.shape.gene_name
        ),
        meaning=Omitted,
    )
    canonical_symbol = computed_field(
        value_expression("UNIPROT:").append(
            variants.shape.accession
        ),
        meaning=Omitted,
    )

class RefmetToHmdbRows(Stage(refmet)):
    options = StageOptions(
        name="refmet_to_hmdb_rows",
        definition=Definition(
            grain="one row per reference metabolite and identifier it carries",
            identity=("link_key",),
        ),
    )

    link_key = computed_field(
        refmet.shape.refmet_id.alter_rows().drop_null()
        .append("::")
        .append(refmet.shape.hmdb_id.alter_rows().drop_null()),
        meaning=Omitted,
    )
    source_symbol = computed_field(
        value_expression("REFMET:").append(
            refmet.shape.refmet_id.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )
    canonical_symbol = computed_field(
        value_expression("HMDB:").append(
            refmet.shape.hmdb_id.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )


class RefmetToChebiRows(Stage(refmet)):
    options = StageOptions(
        name="refmet_to_chebi_rows",
        definition=Definition(
            grain="one row per reference metabolite and identifier it carries",
            identity=("link_key",),
        ),
    )

    link_key = computed_field(
        refmet.shape.refmet_id.alter_rows().drop_null()
        .append("::")
        .append(refmet.shape.chebi_id.alter_rows().drop_null()),
        meaning=Omitted,
    )
    source_symbol = computed_field(
        value_expression("REFMET:").append(
            refmet.shape.refmet_id.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )
    canonical_symbol = computed_field(
        value_expression("CHEBI:").append(
            refmet.shape.chebi_id.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )


class RefmetToKeggRows(Stage(refmet)):
    options = StageOptions(
        name="refmet_to_kegg_rows",
        definition=Definition(
            grain="one row per reference metabolite and identifier it carries",
            identity=("link_key",),
        ),
    )

    link_key = computed_field(
        refmet.shape.refmet_id.alter_rows().drop_null()
        .append("::")
        .append(refmet.shape.kegg_id.alter_rows().drop_null()),
        meaning=Omitted,
    )
    source_symbol = computed_field(
        value_expression("REFMET:").append(
            refmet.shape.refmet_id.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )
    canonical_symbol = computed_field(
        value_expression("KEGG:").append(
            refmet.shape.kegg_id.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )


class RefmetToLipidmapsRows(Stage(refmet)):
    options = StageOptions(
        name="refmet_to_lipidmaps_rows",
        definition=Definition(
            grain="one row per reference metabolite and identifier it carries",
            identity=("link_key",),
        ),
    )

    link_key = computed_field(
        refmet.shape.refmet_id.alter_rows().drop_null()
        .append("::")
        .append(refmet.shape.lipidmaps_id.alter_rows().drop_null()),
        meaning=Omitted,
    )
    source_symbol = computed_field(
        value_expression("REFMET:").append(
            refmet.shape.refmet_id.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )
    canonical_symbol = computed_field(
        value_expression("LIPIDMAPS:").append(
            refmet.shape.lipidmaps_id.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )


class RefmetToPubchemRows(Stage(refmet)):
    options = StageOptions(
        name="refmet_to_pubchem_rows",
        definition=Definition(
            grain="one row per reference metabolite and identifier it carries",
            identity=("link_key",),
        ),
    )

    link_key = computed_field(
        refmet.shape.refmet_id.alter_rows().drop_null()
        .append("::")
        .append(refmet.shape.pubchem_cid.alter_rows().drop_null()),
        meaning=Omitted,
    )
    source_symbol = computed_field(
        value_expression("REFMET:").append(
            refmet.shape.refmet_id.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )
    canonical_symbol = computed_field(
        value_expression("PUBCHEM:").append(
            refmet.shape.pubchem_cid.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )


class RefmetToInchikeyRows(Stage(refmet)):
    options = StageOptions(
        name="refmet_to_inchikey_rows",
        definition=Definition(
            grain="one row per reference metabolite and identifier it carries",
            identity=("link_key",),
        ),
    )

    link_key = computed_field(
        refmet.shape.refmet_id.alter_rows().drop_null()
        .append("::")
        .append(refmet.shape.inchi_key.alter_rows().drop_null()),
        meaning=Omitted,
    )
    source_symbol = computed_field(
        value_expression("REFMET:").append(
            refmet.shape.refmet_id.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )
    canonical_symbol = computed_field(
        value_expression("INCHIKEY:").append(
            refmet.shape.inchi_key.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )


class HmdbToChebiRows(Stage(refmet)):
    options = StageOptions(
        name="hmdb_to_chebi_rows",
        definition=Definition(
            grain="one row per reference metabolite stating both systems",
            identity=("link_key",),
        ),
    )

    link_key = computed_field(
        refmet.shape.hmdb_id.alter_rows().drop_null()
        .append("::")
        .append(refmet.shape.chebi_id.alter_rows().drop_null()),
        meaning=Omitted,
    )
    source_symbol = computed_field(
        value_expression("HMDB:").append(
            refmet.shape.hmdb_id.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )
    canonical_symbol = computed_field(
        value_expression("CHEBI:").append(
            refmet.shape.chebi_id.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )


class IpiToAccessionRows(Stage(ipi_rows)):
    options = StageOptions(
        name="ipi_to_accession_rows",
        definition=Definition(
            grain="one row per identifier and the accession the authority maps it to",
            identity=("link_key",),
        ),
    )

    link_key = computed_field(
        ipi_rows.shape.ipi.alter_rows().drop_null()
        .append("::")
        .append(ipi_rows.shape.uniprot.alter_rows().drop_null()),
        meaning=Omitted,
    )
    source_symbol = computed_field(
        value_expression("IPI:").append(ipi_rows.shape.ipi.alter_rows().drop_null()),
        meaning=Omitted,
    )
    canonical_symbol = computed_field(
        value_expression("UNIPROT:").append(
            ipi_rows.shape.uniprot.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )


class EnsemblGeneIdsToEntrezRows(Stage(ensembl_map)):
    options = StageOptions(
        name="ensembl_gene_ids_to_entrez_rows",
        definition=Definition(
            grain="one row per genome-system identifier and the gene identifier it maps to",
            identity=("link_key",),
        ),
    )

    link_key = computed_field(
        ensembl_map.shape.ensembl_gene_identifier.alter_rows()
        .drop_null()
        .append("::")
        .append(ensembl_map.shape.geneid.alter_rows().drop_null()),
        meaning=Omitted,
    )
    source_symbol = computed_field(
        value_expression("ENSEMBL:").append(
            ensembl_map.shape.ensembl_gene_identifier.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )
    canonical_symbol = computed_field(
        value_expression("ENTREZ:").append(
            ensembl_map.shape.geneid.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )


def _stated(value: Selection[Nullable[str]]) -> Selection[bool]:
    return all_of(
        value.default_to("").equals("").not_(),
        value.default_to("").equals("Not Available").not_(),
    )


class AdrecsDrugbankToAccessionRows(Stage(drug_info.where(
    lambda row: _stated(row.drugbank_id)
))):
    options = StageOptions(
        name="adrecs_drugbank_to_accession_rows",
        definition=Definition(
            grain="one row per drug identifier and the DrugBank identifier it maps to",
            identity=("link_key",),
        ),
    )

    link_key = computed_field(
        drug_info.shape.drug_id.alter_rows().drop_null()
        .append("::")
        .append(drug_info.shape.drugbank_id.alter_rows().drop_null()),
        meaning=Omitted,
    )
    source_symbol = computed_field(
        value_expression("BADD:").append(
            drug_info.shape.drug_id.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )
    canonical_symbol = computed_field(
        value_expression("DRUGBANK:").append(
            drug_info.shape.drugbank_id.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )


class AdrecsPubchemToAccessionRows(Stage(drug_info.where(
    lambda row: _stated(row.pubchem_id)
))):
    options = StageOptions(
        name="adrecs_pubchem_to_accession_rows",
        definition=Definition(
            grain="one row per drug identifier and the PubChem identifier it maps to",
            identity=("link_key",),
        ),
    )

    link_key = computed_field(
        drug_info.shape.drug_id.alter_rows().drop_null()
        .append("::")
        .append(drug_info.shape.pubchem_id.alter_rows().drop_null()),
        meaning=Omitted,
    )
    source_symbol = computed_field(
        value_expression("BADD:").append(
            drug_info.shape.drug_id.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )
    canonical_symbol = computed_field(
        value_expression("PUBCHEM:").append(
            drug_info.shape.pubchem_id.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )


class AdrecsMeshToAccessionRows(Stage(drug_info.where(
    lambda row: _stated(row.mesh_id)
))):
    options = StageOptions(
        name="adrecs_mesh_to_accession_rows",
        definition=Definition(
            grain="one row per drug identifier and the MeSH identifier it maps to",
            identity=("link_key",),
        ),
    )

    link_key = computed_field(
        drug_info.shape.drug_id.alter_rows().drop_null()
        .append("::")
        .append(drug_info.shape.mesh_id.alter_rows().drop_null()),
        meaning=Omitted,
    )
    source_symbol = computed_field(
        value_expression("BADD:").append(
            drug_info.shape.drug_id.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )
    canonical_symbol = computed_field(
        value_expression("MESH:").append(
            drug_info.shape.mesh_id.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )


class AdrecsKeggToAccessionRows(Stage(drug_info.where(
    lambda row: _stated(row.kegg_id)
))):
    options = StageOptions(
        name="adrecs_kegg_to_accession_rows",
        definition=Definition(
            grain="one row per drug identifier and the KEGG identifier it maps to",
            identity=("link_key",),
        ),
    )

    link_key = computed_field(
        drug_info.shape.drug_id.alter_rows().drop_null()
        .append("::")
        .append(drug_info.shape.kegg_id.alter_rows().drop_null()),
        meaning=Omitted,
    )
    source_symbol = computed_field(
        value_expression("BADD:").append(
            drug_info.shape.drug_id.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )
    canonical_symbol = computed_field(
        value_expression("KEGG:").append(
            drug_info.shape.kegg_id.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )


class AdrecsTtdToAccessionRows(Stage(drug_info.where(
    lambda row: _stated(row.ttd_id)
))):
    options = StageOptions(
        name="adrecs_ttd_to_accession_rows",
        definition=Definition(
            grain="one row per drug identifier and the TTD identifier it maps to",
            identity=("link_key",),
        ),
    )

    link_key = computed_field(
        drug_info.shape.drug_id.alter_rows().drop_null()
        .append("::")
        .append(drug_info.shape.ttd_id.alter_rows().drop_null()),
        meaning=Omitted,
    )
    source_symbol = computed_field(
        value_expression("BADD:").append(
            drug_info.shape.drug_id.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )
    canonical_symbol = computed_field(
        value_expression("TTD:").append(
            drug_info.shape.ttd_id.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )


class SecondaryAccessionToPrimaryRows(Stage(secondary_accessions)):
    options = StageOptions(
        name="secondary_accession_to_primary_rows",
        definition=Definition(
            grain="one row per secondary accession and the primary it resolves to",
            identity=("link_key",),
        ),
    )

    link_key = computed_field(
        regex_capture(
            secondary_accessions.shape.line.alter_rows().drop_null(),
            value_expression("^([A-Za-z0-9]+)"),
        )
        .append("::")
        .append(
            regex_capture(
                secondary_accessions.shape.line.alter_rows().drop_null(),
                value_expression("^[A-Za-z0-9]+\\s+([A-Za-z0-9]+)"),
            )
        ),
        meaning=Omitted,
    )
    source_symbol = computed_field(
        value_expression("UNIPROT:").append(
            regex_capture(
                secondary_accessions.shape.line.alter_rows().drop_null(),
                value_expression("^([A-Za-z0-9]+)"),
            )
        ),
        meaning=Omitted,
    )
    canonical_symbol = computed_field(
        value_expression("UNIPROT:").append(
            regex_capture(
                secondary_accessions.shape.line.alter_rows().drop_null(),
                value_expression("^[A-Za-z0-9]+\\s+([A-Za-z0-9]+)"),
            )
        ),
        meaning=Omitted,
    )


class PhenolChebiToPubchemRows(Stage(phenol_compounds)):
    options = StageOptions(
        name="phenol_chebi_to_pubchem_rows",
        definition=Definition(
            grain="one row per compound, with its ChEBI and PubChem keys",
            identity=("link_key",),
        ),
    )

    link_key = computed_field(
        phenol_compounds.shape.chebi_id.alter_rows()
        .drop_null()
        .append("::")
        .append(phenol_compounds.shape.pubchem_compound_id.alter_rows().drop_null()),
        meaning=Omitted,
    )
    source_symbol = computed_field(
        value_expression("CHEBI:").append(
            phenol_compounds.shape.chebi_id.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )
    canonical_symbol = computed_field(
        value_expression("PUBCHEM:").append(
            phenol_compounds.shape.pubchem_compound_id.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )


class LipidmapsToChebiRows(Stage(lipids_chebi)):
    options = StageOptions(
        name="lipidmaps_to_chebi_rows",
        definition=Definition(
            grain="one row per lipid, with its lipid and ChEBI keys",
            identity=("link_key",),
        ),
    )

    link_key = computed_field(
        lipids_chebi.shape.lm_id.alter_rows()
        .drop_null()
        .append("::")
        .append(lipids_chebi.shape.chebi_id.alter_rows().drop_null()),
        meaning=Omitted,
    )
    source_symbol = computed_field(
        value_expression("LIPIDMAPS:").append(
            lipids_chebi.shape.lm_id.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )
    canonical_symbol = computed_field(
        value_expression("CHEBI:").append(
            lipids_chebi.shape.chebi_id.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )


class LipidmapsToPubchemRows(Stage(lipids_pubchem)):
    options = StageOptions(
        name="lipidmaps_to_pubchem_rows",
        definition=Definition(
            grain="one row per lipid, with its lipid and PubChem keys",
            identity=("link_key",),
        ),
    )

    link_key = computed_field(
        lipids_pubchem.shape.lm_id.alter_rows()
        .drop_null()
        .append("::")
        .append(lipids_pubchem.shape.pubchem_cid.alter_rows().drop_null()),
        meaning=Omitted,
    )
    source_symbol = computed_field(
        value_expression("LIPIDMAPS:").append(
            lipids_pubchem.shape.lm_id.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )
    canonical_symbol = computed_field(
        value_expression("PUBCHEM:").append(
            lipids_pubchem.shape.pubchem_cid.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )


class LipidmapsToInchiKeyRows(Stage(lipids_inchikey)):
    options = StageOptions(
        name="lipidmaps_to_inchikey_rows",
        definition=Definition(
            grain="one row per lipid, with its lipid and InChI keys",
            identity=("link_key",),
        ),
    )

    link_key = computed_field(
        lipids_inchikey.shape.lm_id.alter_rows()
        .drop_null()
        .append("::")
        .append(lipids_inchikey.shape.inchi_key.alter_rows().drop_null()),
        meaning=Omitted,
    )
    source_symbol = computed_field(
        value_expression("LIPIDMAPS:").append(
            lipids_inchikey.shape.lm_id.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )
    canonical_symbol = computed_field(
        value_expression("INCHIKEY:").append(
            lipids_inchikey.shape.inchi_key.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )


class PubchemToPreferredRows(Stage(pubchem_preferred)):
    options = StageOptions(
        name="pubchem_to_preferred_rows",
        definition=Definition(
            grain="one row per recorded identifier and its preferred identifier",
            identity=("link_key",),
        ),
    )

    link_key = computed_field(
        pubchem_preferred.shape.cid.alter_rows()
        .drop_null()
        .append("::")
        .append(pubchem_preferred.shape.preferred_cid.alter_rows().drop_null()),
        meaning=Omitted,
    )
    source_symbol = computed_field(
        value_expression("PUBCHEM:").append(
            pubchem_preferred.shape.cid.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )
    canonical_symbol = computed_field(
        value_expression("PUBCHEM:").append(
            pubchem_preferred.shape.preferred_cid.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )


class UnichemChemblToPubchemRows(Stage(unichem_cross_references)):
    options = StageOptions(
        name="unichem_chembl_to_pubchem_rows",
        definition=Definition(
            grain="one row per ChEMBL identifier and the PubChem identifier it maps to",
            identity=("link_key",),
        ),
    )

    link_key = computed_field(
        unichem_cross_references.shape.from_identifier.alter_rows()
        .drop_null()
        .append("::")
        .append(unichem_cross_references.shape.to_identifier.alter_rows().drop_null()),
        meaning=Omitted,
    )
    source_symbol = computed_field(
        value_expression("CHEMBL:").append(
            unichem_cross_references.shape.from_identifier.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )
    canonical_symbol = computed_field(
        value_expression("PUBCHEM:").append(
            unichem_cross_references.shape.to_identifier.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )


class HsmToChebiRows(Stage(hsm_chebi)):
    options = StageOptions(
        name="hsm_to_chebi_rows",
        definition=Definition(
            grain="one row per metabolite and the chemical ontology identifier",
            identity=("link_key",),
        ),
    )

    link_key = computed_field(
        hsm_chebi.shape.accession.alter_rows()
        .drop_null()
        .append("::chebi::")
        .append(hsm_chebi.shape.chebi.alter_rows().drop_null()),
        meaning=Omitted,
    )
    source_symbol = computed_field(
        value_expression("HMDB:").append(hsm_chebi.shape.accession.alter_rows().drop_null()),
        meaning=Omitted,
    )
    canonical_symbol = computed_field(
        value_expression("CHEBI:").append(hsm_chebi.shape.chebi.alter_rows().drop_null()),
        meaning=Omitted,
    )


class HsmToKeggRows(Stage(hsm_kegg)):
    options = StageOptions(
        name="hsm_to_kegg_rows",
        definition=Definition(
            grain="one row per metabolite and the pathway-system identifier",
            identity=("link_key",),
        ),
    )

    link_key = computed_field(
        hsm_kegg.shape.accession.alter_rows()
        .drop_null()
        .append("::kegg::")
        .append(hsm_kegg.shape.kegg.alter_rows().drop_null()),
        meaning=Omitted,
    )
    source_symbol = computed_field(
        value_expression("HMDB:").append(hsm_kegg.shape.accession.alter_rows().drop_null()),
        meaning=Omitted,
    )
    canonical_symbol = computed_field(
        value_expression("KEGG:").append(hsm_kegg.shape.kegg.alter_rows().drop_null()),
        meaning=Omitted,
    )


class HsmToPubchemRows(Stage(hsm_pubchem)):
    options = StageOptions(
        name="hsm_to_pubchem_rows",
        definition=Definition(
            grain="one row per metabolite and the compound-system identifier",
            identity=("link_key",),
        ),
    )

    link_key = computed_field(
        hsm_pubchem.shape.accession.alter_rows()
        .drop_null()
        .append("::pubchem::")
        .append(hsm_pubchem.shape.pubchem.alter_rows().drop_null()),
        meaning=Omitted,
    )
    source_symbol = computed_field(
        value_expression("HMDB:").append(
            hsm_pubchem.shape.accession.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )
    canonical_symbol = computed_field(
        value_expression("PUBCHEM:").append(
            hsm_pubchem.shape.pubchem.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )


class HsmToInchiKeyRows(Stage(hsm_inchikey)):
    options = StageOptions(
        name="hsm_to_inchikey_rows",
        definition=Definition(
            grain="one row per metabolite and the structure key",
            identity=("link_key",),
        ),
    )

    link_key = computed_field(
        hsm_inchikey.shape.accession.alter_rows()
        .drop_null()
        .append("::inchikey::")
        .append(hsm_inchikey.shape.inchikey.alter_rows().drop_null()),
        meaning=Omitted,
    )
    source_symbol = computed_field(
        value_expression("HMDB:").append(
            hsm_inchikey.shape.accession.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )
    canonical_symbol = computed_field(
        value_expression("INCHIKEY:").append(
            hsm_inchikey.shape.inchikey.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )


class HsmToDrugbankRows(Stage(hsm_drugbank)):
    options = StageOptions(
        name="hsm_to_drugbank_rows",
        definition=Definition(
            grain="one row per metabolite and the drug-system identifier",
            identity=("link_key",),
        ),
    )

    link_key = computed_field(
        hsm_drugbank.shape.accession.alter_rows()
        .drop_null()
        .append("::drugbank::")
        .append(hsm_drugbank.shape.drugbank.alter_rows().drop_null()),
        meaning=Omitted,
    )
    source_symbol = computed_field(
        value_expression("HMDB:").append(
            hsm_drugbank.shape.accession.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )
    canonical_symbol = computed_field(
        value_expression("DRUGBANK:").append(
            hsm_drugbank.shape.drugbank.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )


class HmdbArchiveToChebiRows(Stage(hmdb_chebi)):
    options = StageOptions(
        name="hmdb_archive_to_chebi_rows",
        definition=Definition(
            grain="one row per metabolite and the chemical ontology identifier",
            identity=("link_key",),
        ),
    )

    link_key = computed_field(
        hmdb_chebi.shape.accession.alter_rows()
        .drop_null()
        .append("::chebi::")
        .append(hmdb_chebi.shape.chebi.alter_rows().drop_null()),
        meaning=Omitted,
    )
    source_symbol = computed_field(
        value_expression("HMDB:").append(
            hmdb_chebi.shape.accession.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )
    canonical_symbol = computed_field(
        value_expression("CHEBI:").append(
            hmdb_chebi.shape.chebi.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )


class HmdbArchiveToKeggRows(Stage(hmdb_kegg)):
    options = StageOptions(
        name="hmdb_archive_to_kegg_rows",
        definition=Definition(
            grain="one row per metabolite and the pathway-system identifier",
            identity=("link_key",),
        ),
    )

    link_key = computed_field(
        hmdb_kegg.shape.accession.alter_rows()
        .drop_null()
        .append("::kegg::")
        .append(hmdb_kegg.shape.kegg.alter_rows().drop_null()),
        meaning=Omitted,
    )
    source_symbol = computed_field(
        value_expression("HMDB:").append(
            hmdb_kegg.shape.accession.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )
    canonical_symbol = computed_field(
        value_expression("KEGG:").append(
            hmdb_kegg.shape.kegg.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )


class HmdbArchiveToPubchemRows(Stage(hmdb_pubchem)):
    options = StageOptions(
        name="hmdb_archive_to_pubchem_rows",
        definition=Definition(
            grain="one row per metabolite and the compound-system identifier",
            identity=("link_key",),
        ),
    )

    link_key = computed_field(
        hmdb_pubchem.shape.accession.alter_rows()
        .drop_null()
        .append("::pubchem::")
        .append(hmdb_pubchem.shape.pubchem.alter_rows().drop_null()),
        meaning=Omitted,
    )
    source_symbol = computed_field(
        value_expression("HMDB:").append(
            hmdb_pubchem.shape.accession.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )
    canonical_symbol = computed_field(
        value_expression("PUBCHEM:").append(
            hmdb_pubchem.shape.pubchem.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )


class HmdbArchiveToInchiKeyRows(Stage(hmdb_inchikey)):
    options = StageOptions(
        name="hmdb_archive_to_inchikey_rows",
        definition=Definition(
            grain="one row per metabolite and the structure key",
            identity=("link_key",),
        ),
    )

    link_key = computed_field(
        hmdb_inchikey.shape.accession.alter_rows()
        .drop_null()
        .append("::inchikey::")
        .append(hmdb_inchikey.shape.inchikey.alter_rows().drop_null()),
        meaning=Omitted,
    )
    source_symbol = computed_field(
        value_expression("HMDB:").append(
            hmdb_inchikey.shape.accession.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )
    canonical_symbol = computed_field(
        value_expression("INCHIKEY:").append(
            hmdb_inchikey.shape.inchikey.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )


class HmdbArchiveToDrugbankRows(Stage(hmdb_drugbank)):
    options = StageOptions(
        name="hmdb_archive_to_drugbank_rows",
        definition=Definition(
            grain="one row per metabolite and the drug-system identifier",
            identity=("link_key",),
        ),
    )

    link_key = computed_field(
        hmdb_drugbank.shape.accession.alter_rows()
        .drop_null()
        .append("::drugbank::")
        .append(hmdb_drugbank.shape.drugbank.alter_rows().drop_null()),
        meaning=Omitted,
    )
    source_symbol = computed_field(
        value_expression("HMDB:").append(
            hmdb_drugbank.shape.accession.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )
    canonical_symbol = computed_field(
        value_expression("DRUGBANK:").append(
            hmdb_drugbank.shape.drugbank.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )


class SwissprotToEntrezRows(Stage(swissprot_entrez)):
    options = StageOptions(
        name="swissprot_to_entrez_rows",
        definition=Definition(
            grain="one row per entry and the gene identifier it states",
            identity=("link_key",),
        ),
    )

    link_key = computed_field(
        swissprot_entrez.shape.accession.alter_rows()
        .drop_null()
        .append("::entrez::")
        .append(swissprot_entrez.shape.value.alter_rows().drop_null()),
        meaning=Omitted,
    )
    source_symbol = computed_field(
        value_expression("UNIPROT:").append(
            swissprot_entrez.shape.accession.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )
    canonical_symbol = computed_field(
        value_expression("ENTREZ:").append(
            swissprot_entrez.shape.value.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )


class SwissprotToRefseqRows(Stage(swissprot_refseq)):
    options = StageOptions(
        name="swissprot_to_refseq_rows",
        definition=Definition(
            grain="one row per entry and the reference-sequence identifier it states",
            identity=("link_key",),
        ),
    )

    link_key = computed_field(
        swissprot_refseq.shape.accession.alter_rows()
        .drop_null()
        .append("::refseq::")
        .append(swissprot_refseq.shape.value.alter_rows().drop_null()),
        meaning=Omitted,
    )
    source_symbol = computed_field(
        value_expression("UNIPROT:").append(
            swissprot_refseq.shape.accession.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )
    canonical_symbol = computed_field(
        value_expression("REFSEQ:").append(
            swissprot_refseq.shape.value.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )


class SwissprotNameToAccessionRows(Stage(swissprot_name)):
    options = StageOptions(
        name="swissprot_name_to_accession_rows",
        definition=Definition(
            grain="one row per entry name and the accession it states",
            identity=("link_key",),
        ),
    )

    link_key = computed_field(
        swissprot_name.shape.value.alter_rows()
        .drop_null()
        .append("::accession::")
        .append(swissprot_name.shape.accession.alter_rows().drop_null()),
        meaning=Omitted,
    )
    source_symbol = computed_field(
        value_expression("UNIPROT_ENTRY:").append(
            swissprot_name.shape.value.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )
    canonical_symbol = computed_field(
        value_expression("UNIPROT:").append(
            swissprot_name.shape.accession.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )


class Recon3dGeneToEntrezRows(Stage(recon3d_genes)):
    options = StageOptions(
        name="recon3d_gene_to_entrez_rows",
        definition=Definition(
            grain="one row per model gene and the gene identifier it states",
            identity=("link_key",),
        ),
    )

    link_key = computed_field(
        recon3d_genes.shape.record.alter_rows()
        .drop_null()
        .append("::entrez::")
        .append(recon3d_genes.shape.value.alter_rows().drop_null()),
        meaning=Omitted,
    )
    source_symbol = computed_field(
        value_expression("BIGG_GENE:").append(
            recon3d_genes.shape.record.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )
    canonical_symbol = computed_field(
        value_expression("ENTREZ:").append(
            recon3d_genes.shape.value.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )


class Imm1415GeneToEntrezRows(Stage(imm1415_genes)):
    options = StageOptions(
        name="imm1415_gene_to_entrez_rows",
        definition=Definition(
            grain="one row per model gene and the gene identifier it states",
            identity=("link_key",),
        ),
    )

    link_key = computed_field(
        imm1415_genes.shape.record.alter_rows()
        .drop_null()
        .append("::entrez::")
        .append(imm1415_genes.shape.value.alter_rows().drop_null()),
        meaning=Omitted,
    )
    source_symbol = computed_field(
        value_expression("BIGG_GENE:").append(
            imm1415_genes.shape.record.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )
    canonical_symbol = computed_field(
        value_expression("ENTREZ:").append(
            imm1415_genes.shape.value.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )


class MetanetxToMnxRows(Stage(metanetx)):
    options = StageOptions(
        name="metanetx_to_mnx_rows",
        definition=Definition(
            grain="one row per source-system identifier and the hub identifier",
            identity=("link_key",),
        ),
    )

    link_key = computed_field(
        metanetx.shape.external.alter_rows()
        .drop_null()
        .append("::mnx::")
        .append(metanetx.shape.mnx.alter_rows().drop_null()),
        meaning=Omitted,
    )
    source_symbol = computed_field(
        upper(metanetx.shape.external.alter_rows().drop_null()),
        meaning=Omitted,
    )
    canonical_symbol = computed_field(
        value_expression("MNX:").append(
            metanetx.shape.mnx.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )
