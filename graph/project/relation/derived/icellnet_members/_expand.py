"""Expand each pair row to one row per member of a multi-subunit side."""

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
from project.relation.source.icellnet.pairs import IcellnetPairs


pairs = IcellnetPairs.row_source()

# A token that is not a gene symbol is read as absent, as the resource's other
# reading does (F-39: a hyphenated token is not distinguished from a
# metabolite-bound gene without a nomenclature).
SYMBOL = value_expression("^([A-Za-z0-9.]+)$")

# The two stages below each handle one side being a single molecule and the other
# being a run of subunits; a row whose two sides are both multi-subunit is read
# by neither, matching the resource's other reading.
simple_receptor = pairs.where(
    lambda row: row.receptor_2.default_to("").equals("")
)
simple_ligand = pairs.where(lambda row: row.ligand_2.default_to("").equals(""))


class LigandMemberRows(Stage(simple_receptor)):
    options = StageOptions(
        name="icellnet_ligand_member_rows",
        definition=Definition(
            grain="one row per pair and member of the ligand side",
            identity=("left_symbol", "right_symbol", "reference"),
        ),
    )

    left_symbol = computed_field(
        regex_capture(
            split_text(
                simple_receptor.shape.ligand_1.default_to("")
                .append("_")
                .append(simple_receptor.shape.ligand_2.default_to(""))
                .append("_")
                .append(simple_receptor.shape.ligand_3.default_to(""))
                .append("_")
                .append(simple_receptor.shape.ligand_4.default_to("")),
                value_expression("_"),
            )
            .alter_rows()
            .expand(),
            SYMBOL,
        ),
        meaning=Omitted,
    )
    right_symbol = computed_field(
        regex_capture(simple_receptor.shape.receptor_1.default_to(""), SYMBOL),
        meaning=Omitted,
    )
    reference = computed_field(
        simple_receptor.shape.reference.default_to(""), meaning=Omitted
    )


class ReceptorMemberRows(Stage(simple_ligand)):
    options = StageOptions(
        name="icellnet_receptor_member_rows",
        definition=Definition(
            grain="one row per pair and member of the receptor side",
            identity=("left_symbol", "right_symbol", "reference"),
        ),
    )

    left_symbol = computed_field(
        regex_capture(simple_ligand.shape.ligand_1.default_to(""), SYMBOL),
        meaning=Omitted,
    )
    right_symbol = computed_field(
        regex_capture(
            split_text(
                simple_ligand.shape.receptor_1.default_to("")
                .append("_")
                .append(simple_ligand.shape.receptor_2.default_to(""))
                .append("_")
                .append(simple_ligand.shape.receptor_3.default_to(""))
                .append("_")
                .append(simple_ligand.shape.receptor_4.default_to(""))
                .append("_")
                .append(simple_ligand.shape.receptor_5.default_to("")),
                value_expression("_"),
            )
            .alter_rows()
            .expand(),
            SYMBOL,
        ),
        meaning=Omitted,
    )
    reference = computed_field(
        simple_ligand.shape.reference.default_to(""), meaning=Omitted
    )
