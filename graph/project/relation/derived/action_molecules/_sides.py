"""Project each action row onto the molecule on one side."""

from ekatlas import (
    Definition,
    Omitted,
    Stage,
    StageOptions,
    computed_field,
)

from project.relation.source.signor.actions import SignorActions


actions = SignorActions.row_source()


class ActingSideRows(Stage(actions)):
    options = StageOptions(
        name="acting_side_rows",
        definition=Definition(
            grain="one row per action, naming the molecule that acts",
            identity=("action_key",),
        ),
    )

    action_key = computed_field(actions.shape.signor_id, meaning=Omitted)
    symbol = computed_field(
        actions.shape.databasea.alter_rows()
        .drop_null()
        .append(":")
        .append(actions.shape.ida.alter_rows().drop_null()),
        meaning=Omitted,
    )
    namespace = computed_field(
        actions.shape.databasea.alter_rows().drop_null(), meaning=Omitted
    )


class ActedOnSideRows(Stage(actions)):
    options = StageOptions(
        name="acted_on_side_rows",
        definition=Definition(
            grain="one row per action, naming the molecule acted on",
            identity=("action_key",),
        ),
    )

    action_key = computed_field(actions.shape.signor_id, meaning=Omitted)
    symbol = computed_field(
        actions.shape.databaseb.alter_rows()
        .drop_null()
        .append(":")
        .append(actions.shape.idb.alter_rows().drop_null()),
        meaning=Omitted,
    )
    namespace = computed_field(
        actions.shape.databaseb.alter_rows().drop_null(), meaning=Omitted
    )
