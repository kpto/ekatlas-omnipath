"""Expand each drug row to one row per listed target cell entry."""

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
from project.relation.source.cancerdrugs_db.targets import CancerdrugsRows


rows = CancerdrugsRows.row_source()


class CancerdrugsMemberRows(Stage(rows)):
    options = StageOptions(
        name="cancerdrugs_member_rows",
        definition=Definition(
            grain="one row per drug and listed target entry",
            identity=("drug_key", "target_token"),
        ),
    )

    # The drug's identifier is written inside a link; the identifier is the text
    # that matches its pattern.
    drug_key = computed_field(
        value_expression("DRUGBANK:").append(
            regex_capture(
                rows.shape.drugbank_id.alter_rows().drop_null(),
                value_expression("(DB\\d+)"),
            )
        ),
        meaning=Omitted,
    )
    drug_name = computed_field(
        rows.shape.product.alter_rows().drop_null(), meaning=Omitted
    )
    target_token = computed_field(
        split_text(
            rows.shape.targets.alter_rows().drop_null(),
            value_expression(";"),
        )
        .alter_rows()
        .expand(),
        meaning=Omitted,
    )
