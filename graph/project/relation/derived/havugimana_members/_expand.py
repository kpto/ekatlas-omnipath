"""Expand each predicted-complex row to one row per subunit it lists."""

from ekatlas import (
    Definition,
    Omitted,
    Stage,
    StageOptions,
    computed_field,
    value_expression,
)

from project.expression.split_text import split_text
from project.relation.source.havugimana.complexes import HavugimanaRows


complexes = HavugimanaRows.row_source()


class HavugimanaSubunitRows(Stage(complexes)):
    options = StageOptions(
        name="havugimana_subunit_rows",
        definition=Definition(
            grain="one row per complex and listed subunit",
            identity=("complex_key", "member_accession"),
        ),
    )

    complex_key = computed_field(
        complexes.shape.predicted_complex.alter_rows().drop_null(), meaning=Omitted
    )
    member_accession = computed_field(
        split_text(
            complexes.shape.co_complex_membership_uniprotkb_ac.alter_rows().drop_null(),
            value_expression(","),
        )
        .alter_rows()
        .expand(),
        meaning=Omitted,
    )
