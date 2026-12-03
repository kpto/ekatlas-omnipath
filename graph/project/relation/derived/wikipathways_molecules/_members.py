"""Project each pathway membership row onto the gene it names."""

from ekatlas import (
    Definition,
    Omitted,
    Stage,
    StageOptions,
    computed_field,
    value_expression,
)

from project.relation.source.wikipathways.members import WikipathwaysMembers


rows = WikipathwaysMembers.row_source()


class WikipathwaysGeneRows(Stage(rows)):
    options = StageOptions(
        name="wikipathways_gene_rows",
        definition=Definition(
            grain="one row per pathway and gene, naming the gene",
            identity=("member_key",),
        ),
    )

    member_key = computed_field(
        rows.shape.member.alter_rows()
        .drop_null()
        .append("::")
        .append(rows.shape.pathway.alter_rows().drop_null()),
        meaning=Omitted,
    )
    symbol = computed_field(
        value_expression("ENTREZ:").append(rows.shape.member.alter_rows().drop_null()),
        meaning=Omitted,
    )
    namespace = computed_field(value_expression("ENTREZ"), meaning=Omitted)
