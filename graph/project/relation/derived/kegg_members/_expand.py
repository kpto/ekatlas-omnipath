"""Expand each gene-set line to one row per listed protein."""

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
from project.relation.source.kegg_pws.gene_sets import KeggGeneSets


sets = KeggGeneSets.row_source()


class KeggMemberRows(Stage(sets)):
    options = StageOptions(
        name="kegg_member_rows",
        definition=Definition(
            grain="one row per pathway and listed protein",
            identity=("pathway_key", "member"),
        ),
    )

    pathway_key = computed_field(
        value_expression("KEGG:").append(
            regex_capture(
                sets.shape.set_id.alter_rows().drop_null(),
                value_expression("([^/]+)$"),
            )
        ),
        meaning=Omitted,
    )
    pathway_name = computed_field(
        regex_capture(
            sets.shape.description.alter_rows().drop_null(),
            value_expression("name: ([^;]+);"),
        ),
        meaning=Omitted,
    )
    member = computed_field(
        split_text(
            sets.shape.members.alter_rows().drop_null(),
            value_expression("\t"),
        )
        .alter_rows()
        .expand(),
        meaning=Omitted,
    )
