"""Expand each pair row to one row per member of a complex side."""

from ekatlas import (
    Definition,
    Omitted,
    Stage,
    StageOptions,
    computed_field,
    value_expression,
)

from project.expression.regex_capture import regex_capture
from project.expression.split_text import split_text
from project.relation.source.cellchatdb.pairs import CellChatPairs


grouped = CellChatPairs.row_source()

# The resource writes a complex as its members joined by an underscore, such as
# 'ITGA3_ITGB1', and a single member as itself. It also writes a gene bound to a
# metabolite with a hyphen, such as 'Glu-SLC17A6', and a few hyphenated gene
# symbols such as 'HLA-A'; the graph cannot tell those apart without a
# nomenclature, so a token with a hyphen is read as absent, which loses the
# hyphenated symbols with the metabolite-bound genes (F-39).
SYMBOL = value_expression("^([A-Za-z0-9.]+)$")


class LigandMemberRows(Stage(grouped)):
    options = StageOptions(
        name="cellchat_ligand_member_rows",
        definition=Definition(
            grain="one row per pair and ligand member",
            identity=("pair_key", "left_symbol"),
        ),
    )

    pair_key = computed_field(
        grouped.shape.interaction_name.alter_rows().drop_null(), meaning=Omitted
    )
    left_symbol = computed_field(
        regex_capture(
            split_text(
                grouped.shape.ligand.alter_rows().drop_null(),
                value_expression("_"),
            )
            .alter_rows()
            .expand(),
            SYMBOL,
        ),
        meaning=Omitted,
    )
    right_symbol = computed_field(
        regex_capture(
            grouped.shape.receptor.alter_rows().drop_null(),
            SYMBOL,
        ),
        meaning=Omitted,
    )


class ReceptorMemberRows(Stage(grouped)):
    options = StageOptions(
        name="cellchat_receptor_member_rows",
        definition=Definition(
            grain="one row per pair and receptor member",
            identity=("pair_key", "right_symbol"),
        ),
    )

    pair_key = computed_field(
        grouped.shape.interaction_name.alter_rows().drop_null(), meaning=Omitted
    )
    left_symbol = computed_field(
        regex_capture(
            grouped.shape.ligand.alter_rows().drop_null(),
            SYMBOL,
        ),
        meaning=Omitted,
    )
    right_symbol = computed_field(
        regex_capture(
            split_text(
                grouped.shape.receptor.alter_rows().drop_null(),
                value_expression("_"),
            )
            .alter_rows()
            .expand(),
            SYMBOL,
        ),
        meaning=Omitted,
    )
