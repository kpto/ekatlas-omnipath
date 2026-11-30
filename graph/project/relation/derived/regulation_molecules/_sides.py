"""Project each regulation row onto the molecule on one side."""

from ekatlas import (
    Definition,
    Omitted,
    Stage,
    StageOptions,
    computed_field,
    value_expression,
)

from project.relation.source.collectri.targets import CollecTriTargets


regulations = CollecTriTargets.row_source()


class RegulatingSideRows(Stage(regulations)):
    options = StageOptions(
        name="regulating_side_rows",
        definition=Definition(
            grain="one row per regulation, naming the molecule that regulates",
            identity=("regulation_key",),
        ),
    )

    regulation_key = computed_field(
        regulations.shape.source.alter_rows()
        .drop_null()
        .append("::REGULATES::")
        .append(regulations.shape.target.alter_rows().drop_null()),
        meaning=Omitted,
    )
    symbol = computed_field(
        value_expression("HGNC:").append(
            regulations.shape.source.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )
    namespace = computed_field(value_expression("HGNC"), meaning=Omitted)


class RegulatedSideRows(Stage(regulations)):
    options = StageOptions(
        name="regulated_side_rows",
        definition=Definition(
            grain="one row per regulation, naming the molecule that is regulated",
            identity=("regulation_key",),
        ),
    )

    regulation_key = computed_field(
        regulations.shape.source.alter_rows()
        .drop_null()
        .append("::REGULATES::")
        .append(regulations.shape.target.alter_rows().drop_null()),
        meaning=Omitted,
    )
    symbol = computed_field(
        value_expression("HGNC:").append(
            regulations.shape.target.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )
    namespace = computed_field(value_expression("HGNC"), meaning=Omitted)
