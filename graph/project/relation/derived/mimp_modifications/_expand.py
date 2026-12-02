"""Expand each site row to one row per kinase name it reports."""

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
from project.relation.source.mimp.sites import MimpSites


sites = MimpSites.row_source()


class MimpKinaseRows(Stage(sites)):
    options = StageOptions(
        name="mimp_kinase_rows",
        definition=Definition(
            grain="one row per site and reported kinase name",
            identity=("site_key", "kinase_name"),
        ),
    )

    site_key = computed_field(
        sites.shape.gene.alter_rows().drop_null()
        .append("::")
        .append(sites.shape.position.alter_rows().drop_null())
        .append("::")
        .append(sites.shape.source.alter_rows().drop_null()),
        meaning=Omitted,
    )
    kinase_name = computed_field(
        split_text(
            sites.shape.kinase.alter_rows().drop_null(),
            value_expression(";"),
        )
        .alter_rows()
        .expand(),
        meaning=Omitted,
    )
    kinase_symbol = computed_field(
        regex_capture(
            split_text(
                sites.shape.kinase.alter_rows().drop_null(),
                value_expression(";"),
            )
            .alter_rows()
            .expand(),
            value_expression("^([A-Z][A-Z0-9-]*)$"),
        ),
        meaning=Omitted,
    )
    substrate_symbol = computed_field(
        sites.shape.gene.alter_rows().drop_null(), meaning=Omitted
    )
    residue = computed_field(
        regex_capture(
            sites.shape.flank.alter_rows().drop_null(),
            value_expression("^.{7}([A-Za-z])"),
        )
        .append(sites.shape.position.alter_rows().drop_null()),
        meaning=Omitted,
    )
    attributed = computed_field(sites.shape.source, meaning=Omitted)
