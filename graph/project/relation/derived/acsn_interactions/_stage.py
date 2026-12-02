"""Resolve each entity pair to the genes the two names stand for."""

from ekatlas import (
    Definition,
    Omitted,
    Stage,
    StageOptions,
    computed_field,
    value_expression,
)

from project.expression.split_text import split_text
from project.relation.source.acsn.names import AcsnNameRows
from project.relation.source.acsn.ppi import AcsnPpiRows


names = AcsnNameRows.row_source()
ppi = AcsnPpiRows.row_source()


class AcsnMemberRows(Stage(names)):
    options = StageOptions(
        name="acsn_member_rows",
        definition=Definition(
            grain="one row per entity name and listed member",
            identity=("set_id", "member"),
        ),
    )

    set_id = computed_field(names.shape.set_id, meaning=Omitted)
    member = computed_field(
        split_text(
            names.shape.members.alter_rows().drop_null(),
            value_expression("\t"),
        )
        .alter_rows()
        .expand(),
        meaning=Omitted,
    )


first_join = ppi.join(
    AcsnMemberRows.row_source(),
    on=lambda row, member: (row.interactor_a, member.set_id),
    how="inner",
)


class AcsnFirstRows(Stage(first_join)):
    options = StageOptions(
        name="acsn_first_rows",
        definition=Definition(
            grain="one row per interaction and member of the first name",
            identity=("interaction_key",),
        ),
    )

    interaction_key = computed_field(
        first_join.shape.left.extract(lambda row: row.interactor_a)
        .alter_rows()
        .drop_null()
        .append("::")
        .append(
            first_join.shape.left.extract(lambda row: row.interactor_b)
            .alter_rows()
            .drop_null()
        )
        .append("::")
        .append(
            first_join.shape.left.extract(lambda row: row.pmid)
            .alter_rows()
            .drop_null()
        ),
        meaning=Omitted,
    )
    member_a = computed_field(
        first_join.shape.right.extract(lambda member: member.member), meaning=Omitted
    )
    interactor_b = computed_field(
        first_join.shape.left.extract(lambda row: row.interactor_b), meaning=Omitted
    )
    interaction_type = computed_field(
        first_join.shape.left.extract(lambda row: row.interaction_type),
        meaning=Omitted,
    )


second_join = AcsnFirstRows.row_source().join(
    AcsnMemberRows.row_source(),
    on=lambda row, member: (row.interactor_b, member.set_id),
    how="inner",
)


class AcsnSecondRows(Stage(second_join)):
    options = StageOptions(
        name="acsn_second_rows",
        definition=Definition(
            grain="one row per interaction and member of each name",
            identity=("interaction_key",),
        ),
    )

    interaction_key = computed_field(
        second_join.shape.left.extract(lambda row: row.interaction_key),
        meaning=Omitted,
    )
    member_a = computed_field(
        second_join.shape.left.extract(lambda row: row.member_a), meaning=Omitted
    )
    member_b = computed_field(
        second_join.shape.right.extract(lambda member: member.member), meaning=Omitted
    )
    interaction_type = computed_field(
        second_join.shape.left.extract(lambda row: row.interaction_type),
        meaning=Omitted,
    )
