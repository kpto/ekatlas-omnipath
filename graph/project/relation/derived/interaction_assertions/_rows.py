"""Project each interaction source onto the neutral assertion shape."""

from ekatlas import (
    Definition,
    Omitted,
    Stage,
    StageOptions,
    computed_field,
    value_expression,
)

from project.expression.regex_capture import regex_capture
from project.expression.upper import upper
from project.relation.derived.binary_interactions.relation import (
    BinaryInteractions,
)
from project.relation.source.dip.interactions import DipInteractions
from project.relation.source.domino.interactions import DominoInteractions
from project.relation.derived.string_pairs.relation import StringPairs
from project.relation.source.hid.interactions import HidInteractions
from project.relation.source.hprd.interactions import HprdInteractions
from project.relation.source.hiii14.interactions import Hiii14Interactions
from project.relation.source.hsn.signalling import HsnSignalling
from project.relation.source.i3d.interactions import I3dInteractions
from project.relation.source.intact.interactions import IntactInteractions
from project.relation.source.matrixdb.interactions import MatrixDbInteractions
from project.relation.source.nrf2ome.pairs import Nrf2omePairs
from project.relation.source.scconnect.pairs import ScconnectPairs
from project.relation.derived.adhesome_pairs.relation import AdhesomePairs
from project.relation.derived.spike_pairs.relation import SpikePairs
from project.relation.source.signalink.interactions import SignalinkInteractions
from project.relation.source.pwcommons.interactions import PwCommonsInteractions


biogrid = BinaryInteractions.row_source()
pathway_commons = PwCommonsInteractions.row_source()
structures = I3dInteractions.row_source()
matrix = MatrixDbInteractions.row_source()
physical = IntactInteractions.row_source()
curated_pairs = DipInteractions.row_source()
domino_pairs = DominoInteractions.row_source()
network_pairs = Nrf2omePairs.row_source()
signalling_pairs = SignalinkInteractions.row_source()
scconnect_pairs = ScconnectPairs.row_source()
adhesion_pairs = AdhesomePairs.row_source()
spike_pairs = SpikePairs.row_source()
scored_pairs = StringPairs.row_source()
literature = HidInteractions.row_source()
curated = HprdInteractions.row_source()
signalling = HsnSignalling.row_source()
screened = Hiii14Interactions.row_source()


class BiogridAssertionRows(Stage(biogrid)):
    options = StageOptions(
        name="biogrid_assertion_rows",
        definition=Definition(
            grain="one row per interaction record, as a pair assertion",
            identity=("assertion_key",),
        ),
    )

    assertion_key = computed_field(
        biogrid.shape.biogrid_interaction_id.alter_rows()
        .drop_null()
        .append("::")
        .append(biogrid.shape.experimental_system.alter_rows().drop_null())
        .append("::")
        .append(biogrid.shape.pubmed_id.alter_rows().drop_null()),
        meaning=Omitted,
    )
    left_key = computed_field(
        value_expression("HGNC:").append(
            biogrid.shape.official_symbol_interactor_a.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )
    right_key = computed_field(
        value_expression("HGNC:").append(
            biogrid.shape.official_symbol_interactor_b.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )
    asserted_by = computed_field(
        biogrid.shape.source_database.default_to("BIOGRID"), meaning=Omitted
    )


class PathwayCommonsAssertionRows(Stage(pathway_commons)):
    options = StageOptions(
        name="pathway_commons_assertion_rows",
        definition=Definition(
            grain="one row per interacting pair, as a pair assertion",
            identity=("assertion_key",),
        ),
    )

    assertion_key = computed_field(
        pathway_commons.shape.interactor_a.alter_rows()
        .drop_null()
        .append("::")
        .append(pathway_commons.shape.interactor_b.alter_rows().drop_null()),
        meaning=Omitted,
    )
    left_key = computed_field(
        value_expression("HGNC:").append(
            pathway_commons.shape.interactor_a.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )
    right_key = computed_field(
        value_expression("HGNC:").append(
            pathway_commons.shape.interactor_b.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )
    asserted_by = computed_field(
        value_expression("PathwayCommons"), meaning=Omitted
    )


class StructureAssertionRows(Stage(structures)):
    options = StageOptions(
        name="structure_assertion_rows",
        definition=Definition(
            grain="one row per structure-derived pair, as a pair assertion",
            identity=("assertion_key",),
        ),
    )

    assertion_key = computed_field(
        structures.shape.prot_a.alter_rows()
        .drop_null()
        .append("::")
        .append(structures.shape.prot_b.alter_rows().drop_null())
        .append("::")
        .append(structures.shape.pdb_id.alter_rows().drop_null()),
        meaning=Omitted,
    )
    left_key = computed_field(
        value_expression("UNIPROT:").append(structures.shape.prot_a.alter_rows().drop_null()),
        meaning=Omitted,
    )
    right_key = computed_field(
        value_expression("UNIPROT:").append(structures.shape.prot_b.alter_rows().drop_null()),
        meaning=Omitted,
    )
    asserted_by = computed_field(value_expression("i3d"), meaning=Omitted)


class LiteratureAssertionRows(Stage(literature)):
    options = StageOptions(
        name="literature_assertion_rows",
        definition=Definition(
            grain="one row per literature-derived pair, as a pair assertion",
            identity=("assertion_key",),
        ),
    )

    assertion_key = computed_field(
        literature.shape.gene_a.alter_rows()
        .drop_null()
        .append("::")
        .append(literature.shape.gene_b.alter_rows().drop_null()),
        meaning=Omitted,
    )
    left_key = computed_field(
        value_expression("ENSEMBL:").append(literature.shape.gene_a.alter_rows().drop_null()),
        meaning=Omitted,
    )
    right_key = computed_field(
        value_expression("ENSEMBL:").append(literature.shape.gene_b.alter_rows().drop_null()),
        meaning=Omitted,
    )
    asserted_by = computed_field(value_expression("Lit-BM"), meaning=Omitted)


class HprdAssertionRows(Stage(curated)):
    options = StageOptions(
        name="hprd_assertion_rows",
        definition=Definition(
            grain="one row per curated pair, as a pair assertion",
            identity=("assertion_key",),
        ),
    )

    assertion_key = computed_field(
        curated.shape.symbol_a.alter_rows()
        .drop_null()
        .append("::")
        .append(curated.shape.symbol_b.alter_rows().drop_null())
        .append("::")
        .append(curated.shape.references.alter_rows().drop_null()),
        meaning=Omitted,
    )
    left_key = computed_field(
        value_expression("HGNC:").append(curated.shape.symbol_a.alter_rows().drop_null()),
        meaning=Omitted,
    )
    right_key = computed_field(
        value_expression("HGNC:").append(curated.shape.symbol_b.alter_rows().drop_null()),
        meaning=Omitted,
    )
    asserted_by = computed_field(value_expression("HPRD"), meaning=Omitted)


class SignallingAssertionRows(Stage(signalling)):
    options = StageOptions(
        name="signalling_assertion_rows",
        definition=Definition(
            grain="one row per directed signalling pair, as a pair assertion",
            identity=("assertion_key",),
        ),
    )

    assertion_key = computed_field(
        signalling.shape.sym_a.alter_rows()
        .drop_null()
        .append("::")
        .append(signalling.shape.sym_b.alter_rows().drop_null())
        .append("::")
        .append(signalling.shape.sign.alter_rows().drop_null()),
        meaning=Omitted,
    )
    left_key = computed_field(
        value_expression("HGNC:").append(signalling.shape.sym_a.alter_rows().drop_null()),
        meaning=Omitted,
    )
    right_key = computed_field(
        value_expression("HGNC:").append(signalling.shape.sym_b.alter_rows().drop_null()),
        meaning=Omitted,
    )
    asserted_by = computed_field(value_expression("WangLab"), meaning=Omitted)


class ScreenAssertionRows(Stage(screened)):
    options = StageOptions(
        name="screen_assertion_rows",
        definition=Definition(
            grain="one row per screened pair, as a pair assertion",
            identity=("assertion_key",),
        ),
    )

    assertion_key = computed_field(
        screened.shape.entrez_gene_ida.alter_rows()
        .drop_null()
        .append("::")
        .append(screened.shape.entrez_gene_idb.alter_rows().drop_null()),
        meaning=Omitted,
    )
    left_key = computed_field(
        value_expression("HGNC:").append(
            screened.shape.gene_symbol_a.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )
    right_key = computed_field(
        value_expression("HGNC:").append(
            screened.shape.gene_symbol_b.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )
    asserted_by = computed_field(value_expression("HI-II-14"), meaning=Omitted)


_TAXID = value_expression(r"^taxid:([0-9]+)")
_SYSTEM = value_expression(r"^([^:]+):")
_IDENTIFIER = value_expression(r'^[^:]+:"?(?:[A-Z]+:)?([^"]+)"?$')


def _absent_or_human(taxid):
    number = regex_capture(taxid.default_to(""), _TAXID)
    return number.equals("").or_(number.equals("9606"))


def _system(identifier):
    return (
        upper(regex_capture(identifier.default_to(""), _SYSTEM))
        .replace(" ", "_")
        .replace("UNIPROTKB", "UNIPROT")
    )


def _identifier(identifier):
    return regex_capture(identifier.default_to(""), _IDENTIFIER)


def _key(identifier):
    return _system(identifier).append(":").append(_identifier(identifier))


class MatrixAssertionRows(Stage(matrix)):
    options = StageOptions(
        name="matrix_assertion_rows",
        definition=Definition(
            grain="one row per matrix interaction whose stated taxa are human or absent, as a pair assertion",
            identity=("assertion_key",),
        ),
    )

    assertion_key = computed_field(
        _key(matrix.shape.id_s_interactor_a)
        .append("::")
        .append(_key(matrix.shape.id_s_interactor_b)),
        meaning=Omitted,
    )
    left_key = computed_field(_key(matrix.shape.id_s_interactor_a), meaning=Omitted)
    right_key = computed_field(_key(matrix.shape.id_s_interactor_b), meaning=Omitted)
    asserted_by = computed_field(value_expression("MatrixDB"), meaning=Omitted)


class IntactAssertionRows(Stage(physical)):
    options = StageOptions(
        name="intact_assertion_rows",
        definition=Definition(
            grain="one row per human interaction record, as a pair assertion",
            identity=("assertion_key",),
        ),
    )

    assertion_key = computed_field(
        _key(physical.shape.id_s_interactor_a)
        .append("::")
        .append(_key(physical.shape.id_s_interactor_b)),
        meaning=Omitted,
    )
    left_key = computed_field(_key(physical.shape.id_s_interactor_a), meaning=Omitted)
    right_key = computed_field(_key(physical.shape.id_s_interactor_b), meaning=Omitted)
    asserted_by = computed_field(value_expression("IntAct"), meaning=Omitted)


_DIP_UNIPROT = value_expression(r"uniprotkb:([A-Za-z0-9-]+)")


def _dip_accession(identifier):
    return regex_capture(identifier.default_to(""), _DIP_UNIPROT)


class DipAssertionRows(Stage(curated_pairs)):
    options = StageOptions(
        name="dip_assertion_rows",
        definition=Definition(
            grain="one row per human curated pair, as a pair assertion",
            identity=("assertion_key",),
        ),
    )

    assertion_key = computed_field(
        _dip_accession(curated_pairs.shape.id_interactor_a)
        .append("::")
        .append(_dip_accession(curated_pairs.shape.id_interactor_b)),
        meaning=Omitted,
    )
    left_key = computed_field(
        value_expression("UNIPROT:").append(
            _dip_accession(curated_pairs.shape.id_interactor_a)
        ),
        meaning=Omitted,
    )
    right_key = computed_field(
        value_expression("UNIPROT:").append(
            _dip_accession(curated_pairs.shape.id_interactor_b)
        ),
        meaning=Omitted,
    )
    asserted_by = computed_field(value_expression("DIP"), meaning=Omitted)


class StringAssertionRows(Stage(scored_pairs)):
    options = StageOptions(
        name="string_assertion_rows",
        definition=Definition(
            grain="one row per scored pair resolved onto two symbols, as a pair assertion",
            identity=("assertion_key",),
        ),
    )

    assertion_key = computed_field(
        scored_pairs.shape.left_key
        .append("::")
        .append(scored_pairs.shape.right_key),
        meaning=Omitted,
    )
    left_key = computed_field(scored_pairs.shape.left_key, meaning=Omitted)
    right_key = computed_field(scored_pairs.shape.right_key, meaning=Omitted)
    asserted_by = computed_field(value_expression("STRING"), meaning=Omitted)


class Nrf2omeAssertionRows(Stage(network_pairs)):
    options = StageOptions(
        name="nrf2ome_assertion_rows",
        definition=Definition(
            grain="one row per curated protein pair, as a pair assertion",
            identity=("assertion_key",),
        ),
    )

    assertion_key = computed_field(
        network_pairs.shape.protein_a.alter_rows()
        .drop_null()
        .append("::")
        .append(network_pairs.shape.protein_b.alter_rows().drop_null())
        .append("::")
        .append(network_pairs.shape.pubmed_id.alter_rows().drop_null()),
        meaning=Omitted,
    )
    left_key = computed_field(
        value_expression("UNIPROT:").append(
            network_pairs.shape.protein_a.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )
    right_key = computed_field(
        value_expression("UNIPROT:").append(
            network_pairs.shape.protein_b.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )
    asserted_by = computed_field(value_expression("Nrf2ome"), meaning=Omitted)


class SignalinkAssertionRows(Stage(signalling_pairs)):
    options = StageOptions(
        name="signalink_assertion_rows",
        definition=Definition(
            grain="one row per curated signalling pair, as a pair assertion",
            identity=("assertion_key",),
        ),
    )

    assertion_key = computed_field(
        signalling_pairs.shape.interactor_a_node_name.alter_rows()
        .drop_null()
        .append("::")
        .append(signalling_pairs.shape.interactor_b_node_name.alter_rows().drop_null()),
        meaning=Omitted,
    )
    left_key = computed_field(
        value_expression("UNIPROT:").append(
            signalling_pairs.shape.interactor_a_node_name.alter_rows()
            .drop_null()
            .after_separator(":")
        ),
        meaning=Omitted,
    )
    right_key = computed_field(
        value_expression("UNIPROT:").append(
            signalling_pairs.shape.interactor_b_node_name.alter_rows()
            .drop_null()
            .after_separator(":")
        ),
        meaning=Omitted,
    )
    asserted_by = computed_field(value_expression("SignaLink3"), meaning=Omitted)


class ScconnectAssertionRows(Stage(scconnect_pairs)):
    options = StageOptions(
        name="scconnect_assertion_rows",
        definition=Definition(
            grain="one row per curated ligand-target pair, as a pair assertion",
            identity=("assertion_key",),
        ),
    )

    assertion_key = computed_field(
        scconnect_pairs.shape.ligand_gene_symbol.alter_rows()
        .drop_null()
        .append("::")
        .append(scconnect_pairs.shape.target_gene_symbol.alter_rows().drop_null()),
        meaning=Omitted,
    )
    left_key = computed_field(
        value_expression("HGNC:").append(
            scconnect_pairs.shape.ligand_gene_symbol.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )
    right_key = computed_field(
        value_expression("HGNC:").append(
            scconnect_pairs.shape.target_gene_symbol.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )
    asserted_by = computed_field(value_expression("Scconnect"), meaning=Omitted)


class SpikeAssertionRows(Stage(spike_pairs)):
    options = StageOptions(
        name="spike_assertion_rows",
        definition=Definition(
            grain="one row per curated interaction resolved to gene names, as a pair assertion",
            identity=("assertion_key",),
        ),
    )

    assertion_key = computed_field(spike_pairs.shape.spike_accession, meaning=Omitted)
    left_key = computed_field(spike_pairs.shape.left_key, meaning=Omitted)
    right_key = computed_field(spike_pairs.shape.right_key, meaning=Omitted)
    asserted_by = computed_field(value_expression("SPIKE"), meaning=Omitted)


class AdhesomeAssertionRows(Stage(adhesion_pairs)):
    options = StageOptions(
        name="adhesome_assertion_rows",
        definition=Definition(
            grain="one row per binding pair and publication, as a pair assertion",
            identity=("assertion_key",),
        ),
    )

    assertion_key = computed_field(
        adhesion_pairs.shape.left_key.append("::")
        .append(adhesion_pairs.shape.right_key)
        .append("::")
        .append(adhesion_pairs.shape.pmid),
        meaning=Omitted,
    )
    left_key = computed_field(adhesion_pairs.shape.left_key, meaning=Omitted)
    right_key = computed_field(adhesion_pairs.shape.right_key, meaning=Omitted)
    asserted_by = computed_field(value_expression("Adhesome"), meaning=Omitted)


class DominoAssertionRows(Stage(domino_pairs)):
    options = StageOptions(
        name="domino_assertion_rows",
        definition=Definition(
            grain="one row per human interaction record, as a pair assertion",
            identity=("assertion_key",),
        ),
    )

    assertion_key = computed_field(
        _key(domino_pairs.shape.id_interactor_a)
        .append("::")
        .append(_key(domino_pairs.shape.id_interactor_b)),
        meaning=Omitted,
    )
    left_key = computed_field(_key(domino_pairs.shape.id_interactor_a), meaning=Omitted)
    right_key = computed_field(
        _key(domino_pairs.shape.id_interactor_b), meaning=Omitted
    )
    asserted_by = computed_field(value_expression("Domino"), meaning=Omitted)
