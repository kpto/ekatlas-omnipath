"""Key each protein-pathway row with the pathway's own identifier."""

from ekatlas import (
    Definition,
    Omitted,
    Stage,
    StageOptions,
    computed_field,
    value_expression,
)

from project.relation.source.reactome.members import ReactomeMemberRows


rows = ReactomeMemberRows.row_source()


class ReactomeMemberKeys(Stage(rows)):
    options = StageOptions(
        name="reactome_member_keys",
        definition=Definition(
            grain="one row per pathway and listed protein",
            identity=("pathway_key", "member"),
        ),
    )

    pathway_key = computed_field(
        value_expression("REACTOME:").append(
            rows.shape.pathway_id.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )
    pathway_name = computed_field(rows.shape.pathway_name, meaning=Omitted)
    member = computed_field(
        rows.shape.uniprot.alter_rows().drop_null(), meaning=Omitted
    )
