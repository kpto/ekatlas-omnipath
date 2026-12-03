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
from project.relation.source.msigdb.gene_sets import MsigdbGeneSets
from project.relation.source.msigdb_go_bp.gene_sets import MsigdbGoBpGeneSets
from project.relation.source.msigdb_kegg.gene_sets import MsigdbKeggGeneSets


sets = MsigdbGeneSets.row_source()
go_bp_sets = MsigdbGoBpGeneSets.row_source()
kegg_sets = MsigdbKeggGeneSets.row_source()


class MsigdbMemberRows(Stage(sets)):
    options = StageOptions(
        name="msigdb_member_rows",
        definition=Definition(
            grain="one row per set and listed gene",
            identity=("pathway_key", "member"),
        ),
    )

    pathway_key = computed_field(
        value_expression("MSIGDB:").append(
            sets.shape.set_id.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )
    # The file's second column is the set's web page; the name is its identifier.
    pathway_name = computed_field(
        sets.shape.set_id.alter_rows().drop_null(), meaning=Omitted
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


class MsigdbGoBpMemberRows(Stage(go_bp_sets)):
    options = StageOptions(
        name="msigdb_go_bp_member_rows",
        definition=Definition(
            grain="one row per set and listed gene",
            identity=("pathway_key", "member"),
        ),
    )

    pathway_key = computed_field(
        value_expression("MSIGDB:").append(
            go_bp_sets.shape.set_id.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )
    pathway_name = computed_field(
        go_bp_sets.shape.set_id.alter_rows().drop_null(), meaning=Omitted
    )
    member = computed_field(
        split_text(
            go_bp_sets.shape.members.alter_rows().drop_null(),
            value_expression("\t"),
        )
        .alter_rows()
        .expand(),
        meaning=Omitted,
    )


class MsigdbKeggMemberRows(Stage(kegg_sets)):
    options = StageOptions(
        name="msigdb_kegg_member_rows",
        definition=Definition(
            grain="one row per set and listed gene",
            identity=("pathway_key", "member"),
        ),
    )

    pathway_key = computed_field(
        value_expression("MSIGDB:").append(
            kegg_sets.shape.set_id.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )
    pathway_name = computed_field(
        kegg_sets.shape.set_id.alter_rows().drop_null(), meaning=Omitted
    )
    member = computed_field(
        split_text(
            kegg_sets.shape.members.alter_rows().drop_null(),
            value_expression("\t"),
        )
        .alter_rows()
        .expand(),
        meaning=Omitted,
    )
