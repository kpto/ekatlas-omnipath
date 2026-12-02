"""The cargo rows state two systems, read as identity links."""

from ekatlas import (
    Definition,
    Omitted,
    Stage,
    StageOptions,
    computed_field,
    value_expression,
)

from project.relation.source.exocarta.cargo import ExoCartaCargo


cargo = ExoCartaCargo.row_source()

rows = cargo.where(
    lambda row: row.entrez_gene_id.alter_rows().drop_null()
    .equals("")
    .not_()
    .and_(row.gene_symbol.alter_rows().drop_null().equals("").not_())
)


class ExoCartaGeneToSymbolRows(Stage(rows)):
    options = StageOptions(
        name="exocarta_gene_to_symbol_rows",
        definition=Definition(
            grain="one row per gene identifier and the symbol it is stated with",
            identity=("link_key",),
        ),
    )

    link_key = computed_field(
        rows.shape.entrez_gene_id.alter_rows().drop_null()
        .append("::")
        .append(rows.shape.gene_symbol.alter_rows().drop_null()),
        meaning=Omitted,
    )
    source_symbol = computed_field(
        value_expression("ENTREZ:").append(
            rows.shape.entrez_gene_id.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )
    canonical_symbol = computed_field(
        value_expression("HGNC:").append(
            rows.shape.gene_symbol.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )
