"""Project each cross-reference row onto the molecule and its canonical form."""

from ekatlas import (
    Definition,
    Omitted,
    Stage,
    StageOptions,
    computed_field,
    value_expression,
)

from project.relation.source.uniprot_idmap.mappings import UniprotIdMapMappings


mappings = UniprotIdMapMappings.row_source()


class EntrezLinkRows(Stage(
    mappings.where(lambda row: row.id_type.default_to("").equals("GeneID"))
)):
    options = StageOptions(
        name="entrez_link_rows",
        definition=Definition(
            grain="one row per cross-reference the source states for a gene identifier",
            identity=("link_key",),
        ),
    )

    link_key = computed_field(
        mappings.shape.uniprot.alter_rows()
        .drop_null()
        .append("::GeneID::")
        .append(mappings.shape.identifier.alter_rows().drop_null()),
        meaning=Omitted,
    )
    source_symbol = computed_field(
        value_expression("ENTREZ:").append(
            mappings.shape.identifier.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )
    canonical_symbol = computed_field(
        value_expression("UNIPROT:").append(
            mappings.shape.uniprot.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )


class GeneSymbolLinkRows(Stage(
    mappings.where(lambda row: row.id_type.default_to("").equals("Gene_Name"))
)):
    options = StageOptions(
        name="gene_symbol_link_rows",
        definition=Definition(
            grain="one row per cross-reference the source states for a gene name",
            identity=("link_key",),
        ),
    )

    link_key = computed_field(
        mappings.shape.uniprot.alter_rows()
        .drop_null()
        .append("::Gene_Name::")
        .append(mappings.shape.identifier.alter_rows().drop_null()),
        meaning=Omitted,
    )
    source_symbol = computed_field(
        value_expression("HGNC:").append(
            mappings.shape.identifier.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )
    canonical_symbol = computed_field(
        value_expression("UNIPROT:").append(
            mappings.shape.uniprot.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )
