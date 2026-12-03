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
from project.relation.source.humap.complexes2 import Humap2Complexes
from project.relation.source.humap.complexes3 import Humap3Complexes


second = Humap2Complexes.row_source()
third = Humap3Complexes.row_source()


class Humap2SubunitRows(Stage(second)):
    options = StageOptions(
        name="humap2_subunit_rows",
        definition=Definition(
            grain="one row per complex and listed subunit",
            identity=("complex_key", "member_accession"),
        ),
    )

    complex_key = computed_field(
        second.shape.humap2_id.alter_rows().drop_null(), meaning=Omitted
    )
    member_accession = computed_field(
        split_text(
            second.shape.uniprot_accs.alter_rows().drop_null(),
            value_expression(" "),
        )
        .alter_rows()
        .expand(),
        meaning=Omitted,
    )


class Humap3SubunitRows(Stage(third)):
    options = StageOptions(
        name="humap3_subunit_rows",
        definition=Definition(
            grain="one row per complex and listed subunit",
            identity=("complex_key", "member_accession"),
        ),
    )

    complex_key = computed_field(
        third.shape.humap3_id.alter_rows().drop_null(), meaning=Omitted
    )
    member_accession = computed_field(
        split_text(
            third.shape.uniprot_accs.alter_rows().drop_null(),
            value_expression(" "),
        )
        .alter_rows()
        .expand(),
        meaning=Omitted,
    )
