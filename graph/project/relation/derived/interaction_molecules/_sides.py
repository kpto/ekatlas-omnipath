"""Project each interaction row onto the molecule on one side."""

from ekatlas import (
    Definition,
    Omitted,
    Stage,
    StageOptions,
    computed_field,
    value_expression,
)

from project.relation.derived.acsn_interactions.relation import AcsnInteractions
from project.relation.derived.adhesome_pairs.relation import AdhesomePairs
from project.relation.derived.binary_interactions.relation import (
    BinaryInteractions,
)
from project.relation.derived.ccmap_interactions.relation import CcmapInteractions
from project.relation.derived.wojtowicz_interactions.relation import (
    WojtowiczInteractions,
)
from project.relation.derived.cpdb_interactions.relation import CpdbInteractions
from project.relation.derived.inweb_pairs.relation import InwebPairs
from project.relation.derived.mrclinksdb_links.relation import MrclinksdbLinks
from project.relation.source.alzpathway.pairs import AlzpathwayRows
from project.relation.source.arn.pairs import ArnRows
from project.relation.source.death.pairs import DeathPairs
from project.relation.source.switches_elm.rows import SwitchesElmRows
from project.relation.source.pmidb.interactions import PmidbInteractions
from project.relation.derived.macrophage_pairs.relation import MacrophagePairs
from project.relation.derived.lmpid_interactions.relation import LmpidInteractions
from project.relation.derived.mppi_interactions.relation import MppiInteractions
from project.relation.derived.netpath_interactions.relation import (
    NetPathInteractions,
)
from project.relation.source.innatedb.ppi import InnateDbInteractions


interactions = BinaryInteractions.row_source()
exchange_interactions = InnateDbInteractions.row_source()
adhesion = AdhesomePairs.row_source()
netpath_interactions = NetPathInteractions.row_source()
cpdb_interactions = CpdbInteractions.row_source()
map_interactions = CcmapInteractions.row_source()
screen_pairs = WojtowiczInteractions.row_source()
mppi_interactions = MppiInteractions.row_source()
motif_pairs = LmpidInteractions.row_source()
acsn_pairs = AcsnInteractions.row_source()
inweb_pairs = InwebPairs.row_source()
links = MrclinksdbLinks.row_source()
disease_pairs = AlzpathwayRows.row_source()
sl_pairs = ArnRows.row_source()
macrophage_pairs = MacrophagePairs.row_source()
deathdomain_pairs = DeathPairs.row_source()
switch_rows = SwitchesElmRows.row_source()
metabolite_interactions = PmidbInteractions.row_source()


class FirstInteractorRows(Stage(interactions)):
    options = StageOptions(
        name="first_interactor_rows",
        definition=Definition(
            grain="one row per interaction record, naming the first interactor",
            identity=("interaction_key",),
        ),
    )

    interaction_key = computed_field(
        interactions.shape.biogrid_interaction_id.alter_rows()
        .drop_null()
        .append("::")
        .append(interactions.shape.experimental_system.alter_rows().drop_null())
        .append("::")
        .append(interactions.shape.pubmed_id.alter_rows().drop_null()),
        meaning=Omitted,
    )
    symbol = computed_field(
        value_expression("HGNC:").append(
            interactions.shape.official_symbol_interactor_a.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )
    namespace = computed_field(value_expression("HGNC"), meaning=Omitted)


class SecondInteractorRows(Stage(interactions)):
    options = StageOptions(
        name="second_interactor_rows",
        definition=Definition(
            grain="one row per interaction record, naming the second interactor",
            identity=("interaction_key",),
        ),
    )

    interaction_key = computed_field(
        interactions.shape.biogrid_interaction_id.alter_rows()
        .drop_null()
        .append("::")
        .append(interactions.shape.experimental_system.alter_rows().drop_null())
        .append("::")
        .append(interactions.shape.pubmed_id.alter_rows().drop_null()),
        meaning=Omitted,
    )
    symbol = computed_field(
        value_expression("HGNC:").append(
            interactions.shape.official_symbol_interactor_b.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )
    namespace = computed_field(value_expression("HGNC"), meaning=Omitted)


class ExchangeFirstInteractorRows(Stage(exchange_interactions)):
    options = StageOptions(
        name="exchange_first_interactor_rows",
        definition=Definition(
            grain="one row per interaction record, naming the first participant",
            identity=("interaction_key",),
        ),
    )

    interaction_key = computed_field(
        exchange_interactions.shape.unique_identifier_a.alter_rows()
        .drop_null()
        .append("::")
        .append(exchange_interactions.shape.unique_identifier_b.alter_rows().drop_null())
        .append("::")
        .append(exchange_interactions.shape.pmid.alter_rows().drop_null()),
        meaning=Omitted,
    )
    symbol = computed_field(
        exchange_interactions.shape.unique_identifier_a.alter_rows().drop_null(),
        meaning=Omitted,
    )
    namespace = computed_field(
        exchange_interactions.shape.unique_identifier_a.alter_rows()
        .drop_null()
        .before_separator(":"),
        meaning=Omitted,
    )


class ExchangeSecondInteractorRows(Stage(exchange_interactions)):
    options = StageOptions(
        name="exchange_second_interactor_rows",
        definition=Definition(
            grain="one row per interaction record, naming the second participant",
            identity=("interaction_key",),
        ),
    )

    interaction_key = computed_field(
        exchange_interactions.shape.unique_identifier_a.alter_rows()
        .drop_null()
        .append("::")
        .append(exchange_interactions.shape.unique_identifier_b.alter_rows().drop_null())
        .append("::")
        .append(exchange_interactions.shape.pmid.alter_rows().drop_null()),
        meaning=Omitted,
    )
    symbol = computed_field(
        exchange_interactions.shape.unique_identifier_b.alter_rows().drop_null(),
        meaning=Omitted,
    )
    namespace = computed_field(
        exchange_interactions.shape.unique_identifier_b.alter_rows()
        .drop_null()
        .before_separator(":"),
        meaning=Omitted,
    )


class AdhesomeFirstInteractorRows(Stage(adhesion)):
    options = StageOptions(
        name="adhesome_first_interactor_rows",
        definition=Definition(
            grain="one row per binding row, naming the first protein",
            identity=("interaction_key",),
        ),
    )

    interaction_key = computed_field(
        adhesion.shape.left_key.append("::")
        .append(adhesion.shape.right_key)
        .append("::")
        .append(adhesion.shape.pmid),
        meaning=Omitted,
    )
    symbol = computed_field(adhesion.shape.left_key, meaning=Omitted)
    namespace = computed_field(value_expression("HGNC"), meaning=Omitted)


class AdhesomeSecondInteractorRows(Stage(adhesion)):
    options = StageOptions(
        name="adhesome_second_interactor_rows",
        definition=Definition(
            grain="one row per binding row, naming the second protein",
            identity=("interaction_key",),
        ),
    )

    interaction_key = computed_field(
        adhesion.shape.left_key.append("::")
        .append(adhesion.shape.right_key)
        .append("::")
        .append(adhesion.shape.pmid),
        meaning=Omitted,
    )
    symbol = computed_field(adhesion.shape.right_key, meaning=Omitted)
    namespace = computed_field(value_expression("HGNC"), meaning=Omitted)


class NetPathFirstInteractorRows(Stage(netpath_interactions)):
    options = StageOptions(
        name="netpath_first_interactor_rows",
        definition=Definition(
            grain="one row per interaction, naming the first participant",
            identity=("interaction_key",),
        ),
    )

    interaction_key = computed_field(
        netpath_interactions.shape.symbol_a.append("::")
        .append(netpath_interactions.shape.symbol_b)
        .append("::")
        .append(netpath_interactions.shape.pmid),
        meaning=Omitted,
    )
    symbol = computed_field(netpath_interactions.shape.symbol_a, meaning=Omitted)
    namespace = computed_field(value_expression("HGNC"), meaning=Omitted)


class NetPathSecondInteractorRows(Stage(netpath_interactions)):
    options = StageOptions(
        name="netpath_second_interactor_rows",
        definition=Definition(
            grain="one row per interaction, naming the second participant",
            identity=("interaction_key",),
        ),
    )

    interaction_key = computed_field(
        netpath_interactions.shape.symbol_a.append("::")
        .append(netpath_interactions.shape.symbol_b)
        .append("::")
        .append(netpath_interactions.shape.pmid),
        meaning=Omitted,
    )
    symbol = computed_field(netpath_interactions.shape.symbol_b, meaning=Omitted)
    namespace = computed_field(value_expression("HGNC"), meaning=Omitted)


class CpdbFirstInteractorRows(Stage(cpdb_interactions)):
    options = StageOptions(
        name="cpdb_first_interactor_rows",
        definition=Definition(
            grain="one row per interaction, naming the first participant",
            identity=("interaction_key",),
        ),
    )

    interaction_key = computed_field(
        cpdb_interactions.shape.symbol_a.append("::")
        .append(cpdb_interactions.shape.symbol_b)
        .append("::")
        .append(cpdb_interactions.shape.reference),
        meaning=Omitted,
    )
    symbol = computed_field(cpdb_interactions.shape.symbol_a, meaning=Omitted)
    namespace = computed_field(value_expression("HGNC"), meaning=Omitted)


class CpdbSecondInteractorRows(Stage(cpdb_interactions)):
    options = StageOptions(
        name="cpdb_second_interactor_rows",
        definition=Definition(
            grain="one row per interaction, naming the second participant",
            identity=("interaction_key",),
        ),
    )

    interaction_key = computed_field(
        cpdb_interactions.shape.symbol_a.append("::")
        .append(cpdb_interactions.shape.symbol_b)
        .append("::")
        .append(cpdb_interactions.shape.reference),
        meaning=Omitted,
    )
    symbol = computed_field(cpdb_interactions.shape.symbol_b, meaning=Omitted)
    namespace = computed_field(value_expression("HGNC"), meaning=Omitted)


class MppiFirstInteractorRows(Stage(mppi_interactions)):
    options = StageOptions(
        name="mppi_first_interactor_rows",
        definition=Definition(
            grain="one row per interaction, naming the first participant",
            identity=("interaction_key",),
        ),
    )

    interaction_key = computed_field(
        mppi_interactions.shape.symbol_a.append("::")
        .append(mppi_interactions.shape.symbol_b)
        .append("::")
        .append(mppi_interactions.shape.pmid),
        meaning=Omitted,
    )
    symbol = computed_field(mppi_interactions.shape.symbol_a, meaning=Omitted)
    namespace = computed_field(value_expression("UNIPROT"), meaning=Omitted)


class MppiSecondInteractorRows(Stage(mppi_interactions)):
    options = StageOptions(
        name="mppi_second_interactor_rows",
        definition=Definition(
            grain="one row per interaction, naming the second participant",
            identity=("interaction_key",),
        ),
    )

    interaction_key = computed_field(
        mppi_interactions.shape.symbol_a.append("::")
        .append(mppi_interactions.shape.symbol_b)
        .append("::")
        .append(mppi_interactions.shape.pmid),
        meaning=Omitted,
    )
    symbol = computed_field(mppi_interactions.shape.symbol_b, meaning=Omitted)
    namespace = computed_field(value_expression("UNIPROT"), meaning=Omitted)


class LmpidFirstInteractorRows(Stage(motif_pairs)):
    options = StageOptions(
        name="lmpid_first_interactor_rows",
        definition=Definition(
            grain="one row per interaction, naming the bait protein",
            identity=("interaction_key",),
        ),
    )

    interaction_key = computed_field(
        motif_pairs.shape.left_key.append("::")
        .append(motif_pairs.shape.right_key)
        .append("::")
        .append(motif_pairs.shape.position),
        meaning=Omitted,
    )
    symbol = computed_field(motif_pairs.shape.left_key, meaning=Omitted)
    namespace = computed_field(value_expression("UNIPROT"), meaning=Omitted)


class LmpidSecondInteractorRows(Stage(motif_pairs)):
    options = StageOptions(
        name="lmpid_second_interactor_rows",
        definition=Definition(
            grain="one row per interaction, naming the prey protein",
            identity=("interaction_key",),
        ),
    )

    interaction_key = computed_field(
        motif_pairs.shape.left_key.append("::")
        .append(motif_pairs.shape.right_key)
        .append("::")
        .append(motif_pairs.shape.position),
        meaning=Omitted,
    )
    symbol = computed_field(motif_pairs.shape.right_key, meaning=Omitted)
    namespace = computed_field(value_expression("UNIPROT"), meaning=Omitted)


class AcsnFirstInteractorRows(Stage(acsn_pairs)):
    options = StageOptions(
        name="acsn_first_interactor_rows",
        definition=Definition(
            grain="one row per pair, naming the first gene",
            identity=("interaction_key",),
        ),
    )

    interaction_key = computed_field(
        acsn_pairs.shape.left_symbol.append("::")
        .append(acsn_pairs.shape.right_symbol)
        .append("::")
        .append(acsn_pairs.shape.interaction_kind),
        meaning=Omitted,
    )
    symbol = computed_field(acsn_pairs.shape.left_symbol, meaning=Omitted)
    namespace = computed_field(value_expression("HGNC"), meaning=Omitted)


class AcsnSecondInteractorRows(Stage(acsn_pairs)):
    options = StageOptions(
        name="acsn_second_interactor_rows",
        definition=Definition(
            grain="one row per pair, naming the second gene",
            identity=("interaction_key",),
        ),
    )

    interaction_key = computed_field(
        acsn_pairs.shape.left_symbol.append("::")
        .append(acsn_pairs.shape.right_symbol)
        .append("::")
        .append(acsn_pairs.shape.interaction_kind),
        meaning=Omitted,
    )
    symbol = computed_field(acsn_pairs.shape.right_symbol, meaning=Omitted)
    namespace = computed_field(value_expression("HGNC"), meaning=Omitted)


class InwebFirstInteractorRows(Stage(inweb_pairs)):
    options = StageOptions(
        name="inweb_first_interactor_rows",
        definition=Definition(
            grain="one row per pair and set, naming the first gene",
            identity=("interaction_key",),
        ),
    )

    interaction_key = computed_field(
        inweb_pairs.shape.left_symbol.append("::")
        .append(inweb_pairs.shape.right_symbol)
        .append("::")
        .append(inweb_pairs.shape.asserted_by),
        meaning=Omitted,
    )
    symbol = computed_field(inweb_pairs.shape.left_symbol, meaning=Omitted)
    namespace = computed_field(value_expression("HGNC"), meaning=Omitted)


class InwebSecondInteractorRows(Stage(inweb_pairs)):
    options = StageOptions(
        name="inweb_second_interactor_rows",
        definition=Definition(
            grain="one row per pair and set, naming the second gene",
            identity=("interaction_key",),
        ),
    )

    interaction_key = computed_field(
        inweb_pairs.shape.left_symbol.append("::")
        .append(inweb_pairs.shape.right_symbol)
        .append("::")
        .append(inweb_pairs.shape.asserted_by),
        meaning=Omitted,
    )
    symbol = computed_field(inweb_pairs.shape.right_symbol, meaning=Omitted)
    namespace = computed_field(value_expression("HGNC"), meaning=Omitted)


class MrclinksdbMetaboliteRows(Stage(links)):
    options = StageOptions(
        name="mrclinksdb_metabolite_rows",
        definition=Definition(
            grain="one row per metabolite and protein link, naming the metabolite",
            identity=("interaction_key",),
        ),
    )

    interaction_key = computed_field(
        links.shape.metabolite_key.append("::").append(links.shape.protein_key),
        meaning=Omitted,
    )
    symbol = computed_field(links.shape.metabolite_key, meaning=Omitted)
    namespace = computed_field(value_expression("HMDB"), meaning=Omitted)


class MrclinksdbProteinRows(Stage(links)):
    options = StageOptions(
        name="mrclinksdb_protein_rows",
        definition=Definition(
            grain="one row per metabolite and protein link, naming the protein",
            identity=("interaction_key",),
        ),
    )

    interaction_key = computed_field(
        links.shape.metabolite_key.append("::").append(links.shape.protein_key),
        meaning=Omitted,
    )
    symbol = computed_field(links.shape.protein_key, meaning=Omitted)
    namespace = computed_field(value_expression("UNIPROT"), meaning=Omitted)


class AlzpathwayFirstInteractorRows(Stage(disease_pairs)):
    options = StageOptions(
        name="alzpathway_first_interactor_rows",
        definition=Definition(
            grain="one row per interaction, naming the first protein",
            identity=("interaction_key",),
        ),
    )

    interaction_key = computed_field(
        disease_pairs.shape.source_accession.alter_rows()
        .drop_null()
        .append("::")
        .append(disease_pairs.shape.target_accession.alter_rows().drop_null()),
        meaning=Omitted,
    )
    symbol = computed_field(
        value_expression("UNIPROT:").append(
            disease_pairs.shape.source_accession.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )
    namespace = computed_field(value_expression("UNIPROT"), meaning=Omitted)


class AlzpathwaySecondInteractorRows(Stage(disease_pairs)):
    options = StageOptions(
        name="alzpathway_second_interactor_rows",
        definition=Definition(
            grain="one row per interaction, naming the second protein",
            identity=("interaction_key",),
        ),
    )

    interaction_key = computed_field(
        disease_pairs.shape.source_accession.alter_rows()
        .drop_null()
        .append("::")
        .append(disease_pairs.shape.target_accession.alter_rows().drop_null()),
        meaning=Omitted,
    )
    symbol = computed_field(
        value_expression("UNIPROT:").append(
            disease_pairs.shape.target_accession.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )
    namespace = computed_field(value_expression("UNIPROT"), meaning=Omitted)


class ArnFirstInteractorRows(Stage(sl_pairs)):
    options = StageOptions(
        name="arn_first_interactor_rows",
        definition=Definition(
            grain="one row per interaction, naming the first protein",
            identity=("interaction_key",),
        ),
    )

    interaction_key = computed_field(
        sl_pairs.shape.protein_a.alter_rows()
        .drop_null()
        .append("::")
        .append(sl_pairs.shape.protein_b.alter_rows().drop_null()),
        meaning=Omitted,
    )
    symbol = computed_field(
        value_expression("UNIPROT:").append(
            sl_pairs.shape.protein_a.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )
    namespace = computed_field(value_expression("UNIPROT"), meaning=Omitted)


class ArnSecondInteractorRows(Stage(sl_pairs)):
    options = StageOptions(
        name="arn_second_interactor_rows",
        definition=Definition(
            grain="one row per interaction, naming the second protein",
            identity=("interaction_key",),
        ),
    )

    interaction_key = computed_field(
        sl_pairs.shape.protein_a.alter_rows()
        .drop_null()
        .append("::")
        .append(sl_pairs.shape.protein_b.alter_rows().drop_null()),
        meaning=Omitted,
    )
    symbol = computed_field(
        value_expression("UNIPROT:").append(
            sl_pairs.shape.protein_b.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )
    namespace = computed_field(value_expression("UNIPROT"), meaning=Omitted)


class MacrophageFirstInteractorRows(Stage(macrophage_pairs)):
    options = StageOptions(
        name="macrophage_first_interactor_rows",
        definition=Definition(
            grain="one row per pair, naming the first gene",
            identity=("interaction_key",),
        ),
    )

    interaction_key = computed_field(
        macrophage_pairs.shape.left_symbol.append("::").append(
            macrophage_pairs.shape.right_symbol
        ),
        meaning=Omitted,
    )
    symbol = computed_field(macrophage_pairs.shape.left_symbol, meaning=Omitted)
    namespace = computed_field(value_expression("HGNC"), meaning=Omitted)


class MacrophageSecondInteractorRows(Stage(macrophage_pairs)):
    options = StageOptions(
        name="macrophage_second_interactor_rows",
        definition=Definition(
            grain="one row per pair, naming the second gene",
            identity=("interaction_key",),
        ),
    )

    interaction_key = computed_field(
        macrophage_pairs.shape.left_symbol.append("::").append(
            macrophage_pairs.shape.right_symbol
        ),
        meaning=Omitted,
    )
    symbol = computed_field(macrophage_pairs.shape.right_symbol, meaning=Omitted)
    namespace = computed_field(value_expression("HGNC"), meaning=Omitted)


class CcmapFirstInteractorRows(Stage(map_interactions)):
    options = StageOptions(
        name="ccmap_first_interactor_rows",
        definition=Definition(
            grain="one row per map pair and publication, naming the first protein",
            identity=("interaction_key",),
        ),
    )

    interaction_key = computed_field(
        map_interactions.shape.left_symbol.append("::")
        .append(map_interactions.shape.right_symbol)
        .append("::")
        .append(map_interactions.shape.reference),
        meaning=Omitted,
    )
    symbol = computed_field(map_interactions.shape.left_symbol, meaning=Omitted)
    namespace = computed_field(value_expression("HGNC"), meaning=Omitted)


class CcmapSecondInteractorRows(Stage(map_interactions)):
    options = StageOptions(
        name="ccmap_second_interactor_rows",
        definition=Definition(
            grain="one row per map pair and publication, naming the second protein",
            identity=("interaction_key",),
        ),
    )

    interaction_key = computed_field(
        map_interactions.shape.left_symbol.append("::")
        .append(map_interactions.shape.right_symbol)
        .append("::")
        .append(map_interactions.shape.reference),
        meaning=Omitted,
    )
    symbol = computed_field(map_interactions.shape.right_symbol, meaning=Omitted)
    namespace = computed_field(value_expression("HGNC"), meaning=Omitted)


class WojtowiczFirstInteractorRows(Stage(screen_pairs)):
    options = StageOptions(
        name="wojtowicz_first_interactor_rows",
        definition=Definition(
            grain="one row per screen pair, naming the first protein",
            identity=("interaction_key",),
        ),
    )

    interaction_key = computed_field(
        screen_pairs.shape.left_symbol.append("::").append(
            screen_pairs.shape.right_symbol
        ),
        meaning=Omitted,
    )
    symbol = computed_field(screen_pairs.shape.left_symbol, meaning=Omitted)
    namespace = computed_field(value_expression("HGNC"), meaning=Omitted)


class WojtowiczSecondInteractorRows(Stage(screen_pairs)):
    options = StageOptions(
        name="wojtowicz_second_interactor_rows",
        definition=Definition(
            grain="one row per screen pair, naming the second protein",
            identity=("interaction_key",),
        ),
    )

    interaction_key = computed_field(
        screen_pairs.shape.left_symbol.append("::").append(
            screen_pairs.shape.right_symbol
        ),
        meaning=Omitted,
    )
    symbol = computed_field(screen_pairs.shape.right_symbol, meaning=Omitted)
    namespace = computed_field(value_expression("HGNC"), meaning=Omitted)


class DeathFirstInteractorRows(Stage(deathdomain_pairs)):
    options = StageOptions(
        name="death_first_interactor_rows",
        definition=Definition(
            grain="one row per interaction, naming the first protein",
            identity=("interaction_key",),
        ),
    )

    interaction_key = computed_field(
        deathdomain_pairs.shape.proteina.alter_rows()
        .drop_null()
        .append("::")
        .append(deathdomain_pairs.shape.proteinb.alter_rows().drop_null()),
        meaning=Omitted,
    )
    symbol = computed_field(
        value_expression("HGNC:").append(
            deathdomain_pairs.shape.proteina.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )
    namespace = computed_field(value_expression("HGNC"), meaning=Omitted)


class DeathSecondInteractorRows(Stage(deathdomain_pairs)):
    options = StageOptions(
        name="death_second_interactor_rows",
        definition=Definition(
            grain="one row per interaction, naming the second protein",
            identity=("interaction_key",),
        ),
    )

    interaction_key = computed_field(
        deathdomain_pairs.shape.proteina.alter_rows()
        .drop_null()
        .append("::")
        .append(deathdomain_pairs.shape.proteinb.alter_rows().drop_null()),
        meaning=Omitted,
    )
    symbol = computed_field(
        value_expression("HGNC:").append(
            deathdomain_pairs.shape.proteinb.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )
    namespace = computed_field(value_expression("HGNC"), meaning=Omitted)


class SwitchesElmFirstInteractorRows(Stage(switch_rows)):
    options = StageOptions(
        name="switches_elm_first_interactor_rows",
        definition=Definition(
            grain="one row per switch, naming the first protein",
            identity=("interaction_key",),
        ),
    )

    interaction_key = computed_field(
        switch_rows.shape.id_a.alter_rows()
        .drop_null()
        .append("::")
        .append(switch_rows.shape.id_b.alter_rows().drop_null())
        .append("::")
        .append(switch_rows.shape.switch_id.alter_rows().drop_null()),
        meaning=Omitted,
    )
    symbol = computed_field(
        switch_rows.shape.id_a.alter_rows().drop_null(), meaning=Omitted
    )
    namespace = computed_field(value_expression("UNIPROT"), meaning=Omitted)


class SwitchesElmSecondInteractorRows(Stage(switch_rows)):
    options = StageOptions(
        name="switches_elm_second_interactor_rows",
        definition=Definition(
            grain="one row per switch, naming the second protein",
            identity=("interaction_key",),
        ),
    )

    interaction_key = computed_field(
        switch_rows.shape.id_a.alter_rows()
        .drop_null()
        .append("::")
        .append(switch_rows.shape.id_b.alter_rows().drop_null())
        .append("::")
        .append(switch_rows.shape.switch_id.alter_rows().drop_null()),
        meaning=Omitted,
    )
    symbol = computed_field(
        switch_rows.shape.id_b.alter_rows().drop_null(), meaning=Omitted
    )
    namespace = computed_field(value_expression("UNIPROT"), meaning=Omitted)


class PmidbMetaboliteRows(Stage(metabolite_interactions)):
    options = StageOptions(
        name="pmidb_metabolite_rows",
        definition=Definition(
            grain="one row per interaction, naming the metabolite",
            identity=("interaction_key",),
        ),
    )

    interaction_key = computed_field(
        metabolite_interactions.shape.kegg.alter_rows()
        .drop_null()
        .append("::")
        .append(metabolite_interactions.shape.uniprot_kb_id.alter_rows().drop_null())
        .append("::")
        .append(metabolite_interactions.shape.literature.alter_rows().drop_null()),
        meaning=Omitted,
    )
    symbol = computed_field(
        value_expression("KEGG:").append(
            metabolite_interactions.shape.kegg.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )
    namespace = computed_field(value_expression("KEGG"), meaning=Omitted)


class PmidbProteinRows(Stage(metabolite_interactions)):
    options = StageOptions(
        name="pmidb_protein_rows",
        definition=Definition(
            grain="one row per interaction, naming the protein",
            identity=("interaction_key",),
        ),
    )

    interaction_key = computed_field(
        metabolite_interactions.shape.kegg.alter_rows()
        .drop_null()
        .append("::")
        .append(metabolite_interactions.shape.uniprot_kb_id.alter_rows().drop_null())
        .append("::")
        .append(metabolite_interactions.shape.literature.alter_rows().drop_null()),
        meaning=Omitted,
    )
    symbol = computed_field(
        value_expression("UNIPROT:").append(
            metabolite_interactions.shape.uniprot_kb_id.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )
    namespace = computed_field(value_expression("UNIPROT"), meaning=Omitted)
