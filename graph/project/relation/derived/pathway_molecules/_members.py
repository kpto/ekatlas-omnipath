"""Project each membership row onto the molecule it places in a pathway."""

from ekatlas import (
    Definition,
    Omitted,
    Stage,
    StageOptions,
    computed_field,
    value_expression,
)

from project.relation.source.netpath.membership import NetpathMembership


membership = NetpathMembership.row_source()


class PathwayMemberRows(Stage(membership)):
    options = StageOptions(
        name="pathway_member_rows",
        definition=Definition(
            grain="one row per pathway and molecule",
            identity=("membership_key",),
        ),
    )

    membership_key = computed_field(
        membership.shape.uniprot.alter_rows()
        .drop_null()
        .append("::")
        .append(membership.shape.pathway.alter_rows().drop_null()),
        meaning=Omitted,
    )
    symbol = computed_field(
        value_expression("UNIPROT:").append(
            membership.shape.uniprot.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )
    namespace = computed_field(value_expression("UNIPROT"), meaning=Omitted)
