"""Project each ligand-receptor row onto the molecule on one side."""

from ekatlas import (
    Definition,
    Omitted,
    Stage,
    StageOptions,
    computed_field,
    value_expression,
)

from project.relation.source.connectomedb2020.ligand_receptor import (
    ConnectomeDbPairs,
)
from project.relation.source.cellcall.pairs import CellcallPairs
from project.relation.derived.cellchat_members.relation import CellChatMembers
from project.relation.derived.neuronchat_members.relation import NeuronChatMembers
from project.relation.derived.connectomedb_pairs.relation import ConnectomedbPairs
from project.relation.derived.icellnet_members.relation import IcellnetMembers
from project.relation.source.celltalkdb.pairs import CellTalkPairs
from project.relation.source.cellinker.pairs import CellinkerPairs
from project.relation.source.connectomedb2025.ligand_receptor import (
    ConnectomeDb2025Pairs,
)
from project.relation.source.embrace.pairs import EmbracePairs
from project.relation.source.italk.pairs import ItalkPairs
from project.relation.source.lrdb.pairs import LrdbPairs
from project.relation.source.rami.pairs import RamiPairs
from project.relation.source.baccin2019.pairs import BaccinPairs
from project.relation.source.talklr.pairs import TalklrPairs


pairs = ConnectomeDbPairs.row_source()
workbook = EmbracePairs.row_source()
talklr = TalklrPairs.row_source()
curated = LrdbPairs.row_source()
located = CellinkerPairs.row_source()
later = ConnectomeDb2025Pairs.row_source()
factor_pairs = CellcallPairs.row_source()
literature = CellTalkPairs.row_source()
grouped = CellChatMembers.row_source()
neurotransmission = NeuronChatMembers.row_source()
icellnet = IcellnetMembers.row_source()
named = ItalkPairs.row_source()
full = ConnectomedbPairs.row_source()
fantom_pairs = RamiPairs.row_source()
baccin_pairs = BaccinPairs.row_source()


class LigandSideRows(Stage(pairs)):
    options = StageOptions(
        name="ligand_side_rows",
        definition=Definition(
            grain="one row per pair, naming the ligand",
            identity=("pair_key",),
        ),
    )

    pair_key = computed_field(
        pairs.shape.ligand_gene_symbol.alter_rows()
        .drop_null()
        .append("::")
        .append(pairs.shape.receptor_gene_symbol.alter_rows().drop_null()),
        meaning=Omitted,
    )
    symbol = computed_field(
        value_expression("HGNC:").append(
            pairs.shape.ligand_gene_symbol.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )
    namespace = computed_field(value_expression("HGNC"), meaning=Omitted)


class ReceptorSideRows(Stage(pairs)):
    options = StageOptions(
        name="receptor_side_rows",
        definition=Definition(
            grain="one row per pair, naming the receptor",
            identity=("pair_key",),
        ),
    )

    pair_key = computed_field(
        pairs.shape.ligand_gene_symbol.alter_rows()
        .drop_null()
        .append("::")
        .append(pairs.shape.receptor_gene_symbol.alter_rows().drop_null()),
        meaning=Omitted,
    )
    symbol = computed_field(
        value_expression("HGNC:").append(
            pairs.shape.receptor_gene_symbol.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )
    namespace = computed_field(value_expression("HGNC"), meaning=Omitted)


class WorkbookLigandRows(Stage(workbook)):
    options = StageOptions(
        name="workbook_ligand_rows",
        definition=Definition(
            grain="one row per pair, naming the ligand",
            identity=("pair_key",),
        ),
    )

    pair_key = computed_field(
        workbook.shape.ligand_symbol.alter_rows()
        .drop_null()
        .append("::")
        .append(workbook.shape.receptor_symbol.alter_rows().drop_null()),
        meaning=Omitted,
    )
    symbol = computed_field(
        value_expression("HGNC:").append(
            workbook.shape.ligand_symbol.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )
    namespace = computed_field(value_expression("HGNC"), meaning=Omitted)


class WorkbookReceptorRows(Stage(workbook)):
    options = StageOptions(
        name="workbook_receptor_rows",
        definition=Definition(
            grain="one row per pair, naming the receptor",
            identity=("pair_key",),
        ),
    )

    pair_key = computed_field(
        workbook.shape.ligand_symbol.alter_rows()
        .drop_null()
        .append("::")
        .append(workbook.shape.receptor_symbol.alter_rows().drop_null()),
        meaning=Omitted,
    )
    symbol = computed_field(
        value_expression("HGNC:").append(
            workbook.shape.receptor_symbol.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )
    namespace = computed_field(value_expression("HGNC"), meaning=Omitted)


class TalklrLigandRows(Stage(talklr)):
    options = StageOptions(
        name="talklr_ligand_rows",
        definition=Definition(
            grain="one row per pair, naming the ligand",
            identity=("pair_key",),
        ),
    )

    pair_key = computed_field(
        talklr.shape.ligand_approvedsymbol.alter_rows()
        .drop_null()
        .append("::")
        .append(talklr.shape.receptor_approvedsymbol.alter_rows().drop_null()),
        meaning=Omitted,
    )
    symbol = computed_field(
        value_expression("HGNC:").append(
            talklr.shape.ligand_approvedsymbol.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )
    namespace = computed_field(value_expression("HGNC"), meaning=Omitted)


class TalklrReceptorRows(Stage(talklr)):
    options = StageOptions(
        name="talklr_receptor_rows",
        definition=Definition(
            grain="one row per pair, naming the receptor",
            identity=("pair_key",),
        ),
    )

    pair_key = computed_field(
        talklr.shape.ligand_approvedsymbol.alter_rows()
        .drop_null()
        .append("::")
        .append(talklr.shape.receptor_approvedsymbol.alter_rows().drop_null()),
        meaning=Omitted,
    )
    symbol = computed_field(
        value_expression("HGNC:").append(
            talklr.shape.receptor_approvedsymbol.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )
    namespace = computed_field(value_expression("HGNC"), meaning=Omitted)


class LrdbLigandRows(Stage(curated)):
    options = StageOptions(
        name="lrdb_ligand_rows",
        definition=Definition(
            grain="one row per pair, naming the ligand",
            identity=("pair_key",),
        ),
    )

    pair_key = computed_field(
        curated.shape.ligand.alter_rows()
        .drop_null()
        .append("::")
        .append(curated.shape.receptor.alter_rows().drop_null()),
        meaning=Omitted,
    )
    symbol = computed_field(
        value_expression("HGNC:").append(curated.shape.ligand.alter_rows().drop_null()),
        meaning=Omitted,
    )
    namespace = computed_field(value_expression("HGNC"), meaning=Omitted)


class LrdbReceptorRows(Stage(curated)):
    options = StageOptions(
        name="lrdb_receptor_rows",
        definition=Definition(
            grain="one row per pair, naming the receptor",
            identity=("pair_key",),
        ),
    )

    pair_key = computed_field(
        curated.shape.ligand.alter_rows()
        .drop_null()
        .append("::")
        .append(curated.shape.receptor.alter_rows().drop_null()),
        meaning=Omitted,
    )
    symbol = computed_field(
        value_expression("HGNC:").append(curated.shape.receptor.alter_rows().drop_null()),
        meaning=Omitted,
    )
    namespace = computed_field(value_expression("HGNC"), meaning=Omitted)


class CellinkerLigandRows(Stage(located)):
    options = StageOptions(
        name="cellinker_ligand_rows",
        definition=Definition(
            grain="one row per pair, naming the ligand",
            identity=("pair_key",),
        ),
    )

    pair_key = computed_field(
        located.shape.ligand_symbol.alter_rows()
        .drop_null()
        .append("::")
        .append(located.shape.receptor_symbol.alter_rows().drop_null()),
        meaning=Omitted,
    )
    symbol = computed_field(
        value_expression("HGNC:").append(located.shape.ligand_symbol.alter_rows().drop_null()),
        meaning=Omitted,
    )
    namespace = computed_field(value_expression("HGNC"), meaning=Omitted)


class CellinkerReceptorRows(Stage(located)):
    options = StageOptions(
        name="cellinker_receptor_rows",
        definition=Definition(
            grain="one row per pair, naming the receptor",
            identity=("pair_key",),
        ),
    )

    pair_key = computed_field(
        located.shape.ligand_symbol.alter_rows()
        .drop_null()
        .append("::")
        .append(located.shape.receptor_symbol.alter_rows().drop_null()),
        meaning=Omitted,
    )
    symbol = computed_field(
        value_expression("HGNC:").append(located.shape.receptor_symbol.alter_rows().drop_null()),
        meaning=Omitted,
    )
    namespace = computed_field(value_expression("HGNC"), meaning=Omitted)


class LaterLigandRows(Stage(later)):
    options = StageOptions(
        name="connectomedb2025_ligand_rows",
        definition=Definition(grain="one row per pair, naming the ligand", identity=("pair_key",)),
    )

    pair_key = computed_field(
        later.shape.ligand_symbols.alter_rows().drop_null()
        .append("::").append(later.shape.receptor_symbols.alter_rows().drop_null()),
        meaning=Omitted,
    )
    symbol = computed_field(
        value_expression("HGNC:").append(later.shape.ligand_symbols.alter_rows().drop_null()),
        meaning=Omitted,
    )
    namespace = computed_field(value_expression("HGNC"), meaning=Omitted)


class LaterReceptorRows(Stage(later)):
    options = StageOptions(
        name="connectomedb2025_receptor_rows",
        definition=Definition(grain="one row per pair, naming the receptor", identity=("pair_key",)),
    )

    pair_key = computed_field(
        later.shape.ligand_symbols.alter_rows().drop_null()
        .append("::").append(later.shape.receptor_symbols.alter_rows().drop_null()),
        meaning=Omitted,
    )
    symbol = computed_field(
        value_expression("HGNC:").append(later.shape.receptor_symbols.alter_rows().drop_null()),
        meaning=Omitted,
    )
    namespace = computed_field(value_expression("HGNC"), meaning=Omitted)


class CellcallLigandRows(Stage(factor_pairs)):
    options = StageOptions(
        name="cellcall_ligand_rows",
        definition=Definition(grain="one row per pair, naming the ligand", identity=("pair_key",)),
    )

    pair_key = computed_field(
        factor_pairs.shape.ligand_symbol.alter_rows().drop_null()
        .append("::").append(factor_pairs.shape.receptor_symbol.alter_rows().drop_null()),
        meaning=Omitted,
    )
    symbol = computed_field(
        value_expression("HGNC:").append(factor_pairs.shape.ligand_symbol.alter_rows().drop_null()),
        meaning=Omitted,
    )
    namespace = computed_field(value_expression("HGNC"), meaning=Omitted)


class CellcallReceptorRows(Stage(factor_pairs)):
    options = StageOptions(
        name="cellcall_receptor_rows",
        definition=Definition(grain="one row per pair, naming the receptor", identity=("pair_key",)),
    )

    pair_key = computed_field(
        factor_pairs.shape.ligand_symbol.alter_rows().drop_null()
        .append("::").append(factor_pairs.shape.receptor_symbol.alter_rows().drop_null()),
        meaning=Omitted,
    )
    symbol = computed_field(
        value_expression("HGNC:").append(factor_pairs.shape.receptor_symbol.alter_rows().drop_null()),
        meaning=Omitted,
    )
    namespace = computed_field(value_expression("HGNC"), meaning=Omitted)


class CellTalkLigandRows(Stage(literature)):
    options = StageOptions(
        name="celltalk_ligand_rows",
        definition=Definition(
            grain="one row per pair, naming the ligand",
            identity=("pair_key",),
        ),
    )

    pair_key = computed_field(
        literature.shape.ligand_gene_symbol.alter_rows().drop_null()
        .append("::")
        .append(literature.shape.receptor_gene_symbol.alter_rows().drop_null()),
        meaning=Omitted,
    )
    symbol = computed_field(
        value_expression("HGNC:").append(
            literature.shape.ligand_gene_symbol.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )
    namespace = computed_field(value_expression("HGNC"), meaning=Omitted)


class CellTalkReceptorRows(Stage(literature)):
    options = StageOptions(
        name="celltalk_receptor_rows",
        definition=Definition(
            grain="one row per pair, naming the receptor",
            identity=("pair_key",),
        ),
    )

    pair_key = computed_field(
        literature.shape.ligand_gene_symbol.alter_rows().drop_null()
        .append("::")
        .append(literature.shape.receptor_gene_symbol.alter_rows().drop_null()),
        meaning=Omitted,
    )
    symbol = computed_field(
        value_expression("HGNC:").append(
            literature.shape.receptor_gene_symbol.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )
    namespace = computed_field(value_expression("HGNC"), meaning=Omitted)


class ItalkLigandRows(Stage(named)):
    options = StageOptions(
        name="italk_ligand_rows",
        definition=Definition(
            grain="one row per pair, naming the ligand",
            identity=("pair_key",),
        ),
    )

    pair_key = computed_field(
        named.shape.ligand_approvedsymbol.alter_rows().drop_null()
        .append("::")
        .append(named.shape.receptor_approvedsymbol.alter_rows().drop_null()),
        meaning=Omitted,
    )
    symbol = computed_field(
        value_expression("HGNC:").append(
            named.shape.ligand_approvedsymbol.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )
    namespace = computed_field(value_expression("HGNC"), meaning=Omitted)


class ItalkReceptorRows(Stage(named)):
    options = StageOptions(
        name="italk_receptor_rows",
        definition=Definition(
            grain="one row per pair, naming the receptor",
            identity=("pair_key",),
        ),
    )

    pair_key = computed_field(
        named.shape.ligand_approvedsymbol.alter_rows().drop_null()
        .append("::")
        .append(named.shape.receptor_approvedsymbol.alter_rows().drop_null()),
        meaning=Omitted,
    )
    symbol = computed_field(
        value_expression("HGNC:").append(
            named.shape.receptor_approvedsymbol.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )
    namespace = computed_field(value_expression("HGNC"), meaning=Omitted)


class CellChatLigandRows(Stage(grouped)):
    options = StageOptions(
        name="cellchat_ligand_rows",
        definition=Definition(
            grain="one row per pair, naming the ligand",
            identity=("pair_key",),
        ),
    )

    pair_key = computed_field(
        grouped.shape.left_symbol
        .append("::")
        .append(grouped.shape.right_symbol),
        meaning=Omitted,
    )
    symbol = computed_field(
        value_expression("HGNC:").append(
            grouped.shape.left_symbol
        ),
        meaning=Omitted,
    )
    namespace = computed_field(value_expression("HGNC"), meaning=Omitted)


class CellChatReceptorRows(Stage(grouped)):
    options = StageOptions(
        name="cellchat_receptor_rows",
        definition=Definition(
            grain="one row per pair, naming the receptor",
            identity=("pair_key",),
        ),
    )

    pair_key = computed_field(
        grouped.shape.left_symbol
        .append("::")
        .append(grouped.shape.right_symbol),
        meaning=Omitted,
    )
    symbol = computed_field(
        value_expression("HGNC:").append(
            grouped.shape.right_symbol
        ),
        meaning=Omitted,
    )
    namespace = computed_field(value_expression("HGNC"), meaning=Omitted)


class NeuronChatLigandRows(Stage(neurotransmission)):
    options = StageOptions(
        name="neuronchat_ligand_rows",
        definition=Definition(
            grain="one row per interaction, naming the ligand contributor",
            identity=("pair_key",),
        ),
    )

    pair_key = computed_field(
        neurotransmission.shape.interaction_name
        .append("::")
        .append(neurotransmission.shape.left_symbol)
        .append("::")
        .append(neurotransmission.shape.right_symbol),
        meaning=Omitted,
    )
    symbol = computed_field(
        value_expression("HGNC:").append(neurotransmission.shape.left_symbol),
        meaning=Omitted,
    )
    namespace = computed_field(value_expression("HGNC"), meaning=Omitted)


class NeuronChatReceptorRows(Stage(neurotransmission)):
    options = StageOptions(
        name="neuronchat_receptor_rows",
        definition=Definition(
            grain="one row per interaction, naming the receptor subunit",
            identity=("pair_key",),
        ),
    )

    pair_key = computed_field(
        neurotransmission.shape.interaction_name
        .append("::")
        .append(neurotransmission.shape.left_symbol)
        .append("::")
        .append(neurotransmission.shape.right_symbol),
        meaning=Omitted,
    )
    symbol = computed_field(
        value_expression("HGNC:").append(neurotransmission.shape.right_symbol),
        meaning=Omitted,
    )
    namespace = computed_field(value_expression("HGNC"), meaning=Omitted)


class IcellnetLigandRows(Stage(icellnet)):
    options = StageOptions(
        name="icellnet_ligand_rows",
        definition=Definition(
            grain="one row per pair, naming the ligand",
            identity=("pair_key",),
        ),
    )

    pair_key = computed_field(
        icellnet.shape.left_symbol.append("::").append(icellnet.shape.right_symbol),
        meaning=Omitted,
    )
    symbol = computed_field(
        value_expression("HGNC:").append(icellnet.shape.left_symbol),
        meaning=Omitted,
    )
    namespace = computed_field(value_expression("HGNC"), meaning=Omitted)


class IcellnetReceptorRows(Stage(icellnet)):
    options = StageOptions(
        name="icellnet_receptor_rows",
        definition=Definition(
            grain="one row per pair, naming the receptor",
            identity=("pair_key",),
        ),
    )

    pair_key = computed_field(
        icellnet.shape.left_symbol.append("::").append(icellnet.shape.right_symbol),
        meaning=Omitted,
    )
    symbol = computed_field(
        value_expression("HGNC:").append(icellnet.shape.right_symbol),
        meaning=Omitted,
    )
    namespace = computed_field(value_expression("HGNC"), meaning=Omitted)


class ConnectomedbLigandRows(Stage(full)):
    options = StageOptions(
        name="connectomedb_ligand_rows",
        definition=Definition(
            grain="one row per pair, naming the ligand",
            identity=("pair_key",),
        ),
    )

    pair_key = computed_field(
        full.shape.ligand_gene_symbol.append("::").append(
            full.shape.receptor_gene_symbol
        ),
        meaning=Omitted,
    )
    symbol = computed_field(
        value_expression("HGNC:").append(full.shape.ligand_gene_symbol),
        meaning=Omitted,
    )
    namespace = computed_field(value_expression("HGNC"), meaning=Omitted)


class ConnectomedbReceptorRows(Stage(full)):
    options = StageOptions(
        name="connectomedb_receptor_rows",
        definition=Definition(
            grain="one row per pair, naming the receptor",
            identity=("pair_key",),
        ),
    )

    pair_key = computed_field(
        full.shape.ligand_gene_symbol.append("::").append(
            full.shape.receptor_gene_symbol
        ),
        meaning=Omitted,
    )
    symbol = computed_field(
        value_expression("HGNC:").append(full.shape.receptor_gene_symbol),
        meaning=Omitted,
    )
    namespace = computed_field(value_expression("HGNC"), meaning=Omitted)


class RamiLigandRows(Stage(fantom_pairs)):
    options = StageOptions(
        name="rami_ligand_rows",
        definition=Definition(
            grain="one row per pair, naming the ligand",
            identity=("pair_key",),
        ),
    )

    pair_key = computed_field(
        fantom_pairs.shape.ligand_approvedsymbol.alter_rows()
        .drop_null()
        .append("::")
        .append(fantom_pairs.shape.receptor_approvedsymbol.alter_rows().drop_null()),
        meaning=Omitted,
    )
    symbol = computed_field(
        value_expression("HGNC:").append(
            fantom_pairs.shape.ligand_approvedsymbol.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )
    namespace = computed_field(value_expression("HGNC"), meaning=Omitted)


class RamiReceptorRows(Stage(fantom_pairs)):
    options = StageOptions(
        name="rami_receptor_rows",
        definition=Definition(
            grain="one row per pair, naming the receptor",
            identity=("pair_key",),
        ),
    )

    pair_key = computed_field(
        fantom_pairs.shape.ligand_approvedsymbol.alter_rows()
        .drop_null()
        .append("::")
        .append(fantom_pairs.shape.receptor_approvedsymbol.alter_rows().drop_null()),
        meaning=Omitted,
    )
    symbol = computed_field(
        value_expression("HGNC:").append(
            fantom_pairs.shape.receptor_approvedsymbol.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )
    namespace = computed_field(value_expression("HGNC"), meaning=Omitted)


class BaccinLigandRows(Stage(baccin_pairs)):
    options = StageOptions(
        name="baccin_ligand_rows",
        definition=Definition(
            grain="one row per pair, naming the ligand",
            identity=("pair_key",),
        ),
    )

    pair_key = computed_field(
        baccin_pairs.shape.ligand_mouse.alter_rows()
        .drop_null()
        .append("::")
        .append(baccin_pairs.shape.receptor_mouse.alter_rows().drop_null()),
        meaning=Omitted,
    )
    symbol = computed_field(
        value_expression("HGNC:").append(
            baccin_pairs.shape.ligand_mouse.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )
    namespace = computed_field(value_expression("HGNC"), meaning=Omitted)


class BaccinReceptorRows(Stage(baccin_pairs)):
    options = StageOptions(
        name="baccin_receptor_rows",
        definition=Definition(
            grain="one row per pair, naming the receptor",
            identity=("pair_key",),
        ),
    )

    pair_key = computed_field(
        baccin_pairs.shape.ligand_mouse.alter_rows()
        .drop_null()
        .append("::")
        .append(baccin_pairs.shape.receptor_mouse.alter_rows().drop_null()),
        meaning=Omitted,
    )
    symbol = computed_field(
        value_expression("HGNC:").append(
            baccin_pairs.shape.receptor_mouse.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )
    namespace = computed_field(value_expression("HGNC"), meaning=Omitted)
