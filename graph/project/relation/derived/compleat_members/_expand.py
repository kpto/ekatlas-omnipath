"""Expand each predicted-complex row to one row per gene it lists."""

from ekatlas import (
    Definition,
    Omitted,
    Stage,
    StageOptions,
    computed_field,
    value_expression,
)

from project.expression.split_text import split_text
from project.relation.source.compleat.complexes import CompleatRows


rows = CompleatRows.row_source()


class CompleatSubunitRows(Stage(rows)):
    options = StageOptions(
        name="compleat_subunit_rows",
        definition=Definition(
            grain="one row per complex and listed gene",
            identity=("complex_key", "member_accession"),
        ),
    )

    complex_key = computed_field(
        rows.shape.complex_id.alter_rows().drop_null(), meaning=Omitted
    )
    complex_name = computed_field(
        rows.shape.name.alter_rows().drop_null(), meaning=Omitted
    )
    member_accession = computed_field(
        split_text(
            rows.shape.members.alter_rows().drop_null(),
            value_expression(" "),
        )
        .alter_rows()
        .expand(),
        meaning=Omitted,
    )
