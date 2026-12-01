"""Project each role row onto the molecule it is flagged for."""

from ekatlas import (
    Definition,
    Omitted,
    Stage,
    StageOptions,
    computed_field,
    value_expression,
)

from project.relation.derived.intercellular_roles.relation import IntercellularRoles


roles = IntercellularRoles.row_source()


class RoleMemberRows(Stage(roles)):
    options = StageOptions(
        name="role_member_rows",
        definition=Definition(
            grain="one row per molecule and role the source flags",
            identity=("symbol", "category"),
        ),
    )

    category = computed_field(roles.shape.category, meaning=Omitted)
    symbol = computed_field(roles.shape.symbol, meaning=Omitted)
    namespace = computed_field(
        roles.shape.symbol.before_separator(":"), meaning=Omitted
    )
