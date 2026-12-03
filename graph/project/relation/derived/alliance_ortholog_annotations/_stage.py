"""Name the human gene and its ortholog on each side a pair states them.

A pair states one gene first and the other second, in either species order, so
the steps here take the human gene from whichever side states it and the other
gene as the ortholog.
"""

from ekatlas import (
    Definition,
    Omitted,
    Stage,
    StageOptions,
    computed_field,
    value_expression,
)

from project.relation.source.alliance.orthologs import AllianceOrthologRows


rows = AllianceOrthologRows.row_source()

human_first = rows.where(
    lambda row: row.gene_1_speciesname.default_to("").equals("Homo sapiens")
)
human_second = rows.where(
    lambda row: row.gene_2_speciesname.default_to("").equals("Homo sapiens")
)


class AllianceHumanFirstRows(Stage(human_first)):
    options = StageOptions(
        name="alliance_human_first_rows",
        definition=Definition(
            grain="one row per pair whose first gene is human, naming the human gene",
            identity=("anchor_key",),
        ),
    )

    anchor_key = computed_field(
        human_first.shape.gene_1_symbol.alter_rows()
        .drop_null()
        .append("::")
        .append(human_first.shape.gene_2_symbol.alter_rows().drop_null())
        .append("::")
        .append(human_first.shape.gene_2_speciesname.alter_rows().drop_null()),
        meaning=Omitted,
    )
    symbol = computed_field(
        human_first.shape.gene_1_symbol.alter_rows().drop_null(), meaning=Omitted
    )
    ortholog = computed_field(
        human_first.shape.gene_2_symbol.alter_rows().drop_null(), meaning=Omitted
    )
    ortholog_species = computed_field(
        human_first.shape.gene_2_speciesname.alter_rows().drop_null(),
        meaning=Omitted,
    )


class AllianceHumanSecondRows(Stage(human_second)):
    options = StageOptions(
        name="alliance_human_second_rows",
        definition=Definition(
            grain="one row per pair whose second gene is human, naming the human gene",
            identity=("anchor_key",),
        ),
    )

    anchor_key = computed_field(
        human_second.shape.gene_2_symbol.alter_rows()
        .drop_null()
        .append("::")
        .append(human_second.shape.gene_1_symbol.alter_rows().drop_null())
        .append("::")
        .append(human_second.shape.gene_1_speciesname.alter_rows().drop_null()),
        meaning=Omitted,
    )
    symbol = computed_field(
        human_second.shape.gene_2_symbol.alter_rows().drop_null(), meaning=Omitted
    )
    ortholog = computed_field(
        human_second.shape.gene_1_symbol.alter_rows().drop_null(), meaning=Omitted
    )
    ortholog_species = computed_field(
        human_second.shape.gene_1_speciesname.alter_rows().drop_null(),
        meaning=Omitted,
    )
