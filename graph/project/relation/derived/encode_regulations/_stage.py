"""Name the factor and the microRNA each line states, whichever order it writes.

Each line states the same pair, a transcription factor and a microRNA, but the
tag between them says which endpoint is written first, so the steps here take
the factor from the endpoint the tag says is the factor.
"""

from ekatlas import (
    Definition,
    Omitted,
    Stage,
    StageOptions,
    computed_field,
    value_expression,
)

from project.relation.source.encode.tf_mirna import EncodeTfMirnaRows


rows = EncodeTfMirnaRows.row_source()

factor_first = rows.where(
    lambda row: row.relation_tag.default_to("").equals("(TF-miRNA)")
)
micro_rna_first = rows.where(
    lambda row: row.relation_tag.default_to("").equals("(miRNA-TF)")
)


class EncodeForwardRows(Stage(factor_first)):
    options = StageOptions(
        name="encode_forward_rows",
        definition=Definition(
            grain="one row per factor-first line, naming the factor and the microRNA",
            identity=("pair_key",),
        ),
    )

    pair_key = computed_field(
        factor_first.shape.first_token.alter_rows()
        .drop_null()
        .append("::")
        .append(factor_first.shape.second_token.alter_rows().drop_null()),
        meaning=Omitted,
    )
    left_key = computed_field(
        value_expression("HGNC:").append(
            factor_first.shape.first_token.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )
    right_key = computed_field(
        value_expression("MIRNA:").append(
            factor_first.shape.second_token.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )


class EncodeReverseRows(Stage(micro_rna_first)):
    options = StageOptions(
        name="encode_reverse_rows",
        definition=Definition(
            grain="one row per microRNA-first line, naming the factor and the microRNA",
            identity=("pair_key",),
        ),
    )

    pair_key = computed_field(
        micro_rna_first.shape.first_token.alter_rows()
        .drop_null()
        .append("::")
        .append(micro_rna_first.shape.second_token.alter_rows().drop_null()),
        meaning=Omitted,
    )
    left_key = computed_field(
        value_expression("HGNC:").append(
            micro_rna_first.shape.second_token.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )
    right_key = computed_field(
        value_expression("MIRNA:").append(
            micro_rna_first.shape.first_token.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )
