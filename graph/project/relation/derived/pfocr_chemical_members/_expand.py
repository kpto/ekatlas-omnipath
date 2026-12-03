"""Expand each chemical-set line to one row per listed chemical."""

from ekatlas import (
    Definition,
    Omitted,
    Stage,
    StageOptions,
    computed_field,
    value_expression,
)

from project.expression.split_text import split_text
from project.expression.upper import upper
from project.relation.source.pfocr.chemical_sets import PfocrChemicalSets


sets = PfocrChemicalSets.row_source()


class PfocrChemicalMemberRows(Stage(sets)):
    options = StageOptions(
        name="pfocr_chemical_member_rows",
        definition=Definition(
            grain="one row per figure and listed chemical",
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
    # The file writes the chemical's system in lower case; the graph keys the
    # system in upper case, so the value vocabulary changes the case and nothing
    # else.
    member = computed_field(
        upper(
            split_text(
                sets.shape.members.alter_rows().drop_null(),
                value_expression("\t"),
            )
            .alter_rows()
            .expand()
        ),
        meaning=Omitted,
    )
