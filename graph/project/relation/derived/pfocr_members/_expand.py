"""Expand each gene-set line to one row per listed gene."""

from ekatlas import (
    Definition,
    Omitted,
    Stage,
    StageOptions,
    computed_field,
    value_expression,
)

from project.expression.split_text import split_text
from project.relation.source.pfocr.gene_sets import PfocrGeneSets


sets = PfocrGeneSets.row_source()


class PfocrMemberRows(Stage(sets)):
    options = StageOptions(
        name="pfocr_member_rows",
        definition=Definition(
            grain="one row per figure and listed gene",
            identity=("pathway_key", "member"),
        ),
    )

    pathway_key = computed_field(
        value_expression("PFOCR:").append(
            sets.shape.set_id.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )
    pathway_name = computed_field(
        sets.shape.description.alter_rows().drop_null(), meaning=Omitted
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
