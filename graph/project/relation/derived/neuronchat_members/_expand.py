"""Expand each interaction row to one row per ligand contributor and receptor."""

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
from project.relation.source.neuronchat.interactions import NeuronchatInteractions


grouped = NeuronchatInteractions.row_source()

# A symbol is taken as itself; a cell that holds several symbols is joined by a
# semicolon and is not a single symbol, so the other expansion supplies its rows.
SYMBOL = value_expression("^([A-Za-z0-9._-]+)$")


class LigandContributorRows(Stage(grouped)):
    options = StageOptions(
        name="neuronchat_ligand_contributor_rows",
        definition=Definition(
            grain="one row per interaction and ligand contributor",
            identity=("pair_key", "left_symbol"),
        ),
    )

    pair_key = computed_field(
        grouped.shape.interaction_name.alter_rows().drop_null(), meaning=Omitted
    )
    left_symbol = computed_field(
        regex_capture(
            split_text(
                grouped.shape.lig_contributor.alter_rows().drop_null(),
                value_expression(";"),
            )
            .alter_rows()
            .expand(),
            SYMBOL,
        ),
        meaning=Omitted,
    )
    right_symbol = computed_field(
        regex_capture(
            grouped.shape.receptor_subunit.alter_rows().drop_null(),
            SYMBOL,
        ),
        meaning=Omitted,
    )


class ReceptorSubunitRows(Stage(grouped)):
    options = StageOptions(
        name="neuronchat_receptor_subunit_rows",
        definition=Definition(
            grain="one row per interaction and receptor subunit",
            identity=("pair_key", "right_symbol"),
        ),
    )

    pair_key = computed_field(
        grouped.shape.interaction_name.alter_rows().drop_null(), meaning=Omitted
    )
    left_symbol = computed_field(
        regex_capture(
            grouped.shape.lig_contributor.alter_rows().drop_null(),
            SYMBOL,
        ),
        meaning=Omitted,
    )
    right_symbol = computed_field(
        regex_capture(
            split_text(
                grouped.shape.receptor_subunit.alter_rows().drop_null(),
                value_expression(";"),
            )
            .alter_rows()
            .expand(),
            SYMBOL,
        ),
        meaning=Omitted,
    )
