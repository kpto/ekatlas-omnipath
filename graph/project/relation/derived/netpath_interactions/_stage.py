"""Resolve each binary interaction's two participants onto the symbols they carry.

The export lists a participant by a reference local to its entry, so the steps
here scope by the entry and the document before matching an interactor, and only
then name the molecule each side is.
"""

from ekatlas import (
    Definition,
    Omitted,
    Stage,
    StageOptions,
    all_of,
    any_of,
    computed_field,
    value_expression,
)

from project.relation.source.netpath_psimi.interactions import (
    NetPathInteractionRows,
)
from project.relation.source.netpath_psimi.interactors import (
    NetPathInteractorRows,
)


# A binary interaction is one that lists exactly two participants; the export
# also states larger ones, which are not a pair.
interactions = NetPathInteractionRows.row_source().where(
    lambda row: all_of(
        row.participant_1.default_to("").equals("").not_(),
        row.participant_2.default_to("").equals("").not_(),
        row.participant_3.default_to("").equals(""),
    )
)

# The molecule keys are human gene symbols, so the join keeps the interactive
# organisms the graph's other interaction sources cover.
interactors = NetPathInteractorRows.row_source().where(
    lambda row: any_of(
        row.taxid.default_to("").equals("9606"),
        row.taxid.default_to("").equals("10090"),
        row.taxid.default_to("").equals("10116"),
    )
)

first_join = interactions.join(
    interactors,
    on=lambda row, actor: (
        row.source_file.default_to("")
        .append("::")
        .append(row.entry.default_to(""))
        .append("::")
        .append(row.participant_1.default_to("")),
        actor.source_file.default_to("")
        .append("::")
        .append(actor.entry.default_to(""))
        .append("::")
        .append(actor.id.default_to("")),
    ),
    how="inner",
)


class NetPathFirstRows(Stage(first_join)):
    options = StageOptions(
        name="netpath_first_rows",
        definition=Definition(
            grain="one row per binary interaction, naming the first participant",
            identity=("interaction_key",),
        ),
    )

    interaction_key = computed_field(
        first_join.shape.left.extract(lambda row: row.source_file)
        .alter_rows()
        .drop_null()
        .append("::")
        .append(
            first_join.shape.left.extract(lambda row: row.entry)
            .alter_rows()
            .drop_null()
        )
        .append("::")
        .append(
            first_join.shape.left.extract(lambda row: row.id).alter_rows().drop_null()
        ),
        meaning=Omitted,
    )
    source_file = computed_field(
        first_join.shape.left.extract(lambda row: row.source_file),
        meaning=Omitted,
    )
    entry = computed_field(
        first_join.shape.left.extract(lambda row: row.entry), meaning=Omitted
    )
    symbol_a = computed_field(
        value_expression("HGNC:").append(
            first_join.shape.right.extract(lambda row: row.short_label)
            .alter_rows()
            .drop_null()
        ),
        meaning=Omitted,
    )
    participant_2 = computed_field(
        first_join.shape.left.extract(lambda row: row.participant_2),
        meaning=Omitted,
    )
    interaction_type = computed_field(
        first_join.shape.left.extract(lambda row: row.type_label), meaning=Omitted
    )
    interaction_type_id = computed_field(
        first_join.shape.left.extract(lambda row: row.type_id), meaning=Omitted
    )
    pmid = computed_field(
        first_join.shape.left.extract(lambda row: row.pmid), meaning=Omitted
    )


second_join = NetPathFirstRows.row_source().join(
    interactors,
    on=lambda row, actor: (
        row.source_file.default_to("")
        .append("::")
        .append(row.entry.default_to(""))
        .append("::")
        .append(row.participant_2.default_to("")),
        actor.source_file.default_to("")
        .append("::")
        .append(actor.entry.default_to(""))
        .append("::")
        .append(actor.id.default_to("")),
    ),
    how="inner",
)


class NetPathSecondRows(Stage(second_join)):
    options = StageOptions(
        name="netpath_second_rows",
        definition=Definition(
            grain="one row per binary interaction, naming both participants",
            identity=("interaction_key",),
        ),
    )

    interaction_key = computed_field(
        second_join.shape.left.extract(lambda row: row.interaction_key),
        meaning=Omitted,
    )
    symbol_a = computed_field(
        second_join.shape.left.extract(lambda row: row.symbol_a), meaning=Omitted
    )
    symbol_b = computed_field(
        value_expression("HGNC:").append(
            second_join.shape.right.extract(lambda row: row.short_label)
            .alter_rows()
            .drop_null()
        ),
        meaning=Omitted,
    )
    interaction_type = computed_field(
        second_join.shape.left.extract(lambda row: row.interaction_type),
        meaning=Omitted,
    )
    interaction_type_id = computed_field(
        second_join.shape.left.extract(lambda row: row.interaction_type_id),
        meaning=Omitted,
    )
    pmid = computed_field(
        second_join.shape.left.extract(lambda row: row.pmid), meaning=Omitted
    )
