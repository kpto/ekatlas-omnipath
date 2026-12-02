"""The metabolite links a metabolic-model collection states, read as one row per link."""

from ekatlas import (
    Definition,
    Omitted,
    Stage,
    StageOptions,
    any_of,
    computed_field,
    value_expression,
)

from project.expression.regex_capture import regex_capture
from project.expression.split_text import split_text
from project.relation.source.bigg.metabolites import BiggMetabolites


rows = BiggMetabolites.row_source()

# The collection packs its links into one column as '<system>: <address>' runs,
# separated by semicolons; the identifier is the address's last segment.
_part = (
    split_text(rows.shape.database_links.alter_rows().drop_null(), value_expression(";"))
    .alter_rows()
    .expand()
)


class BiggLinkRows(Stage(rows)):
    options = StageOptions(
        name="bigg_link_rows",
        definition=Definition(
            grain="one row per metabolite and link it carries",
            identity=("link_key",),
        ),
    )

    link_key = computed_field(
        rows.shape.bigg_id.alter_rows().drop_null()
        .append("::")
        .append(_part),
        meaning=Omitted,
    )
    bigg_id = computed_field(rows.shape.bigg_id.alter_rows().drop_null(), meaning=Omitted)
    system = computed_field(
        regex_capture(_part, value_expression("^([^:]+):")), meaning=Omitted
    )
    identifier = computed_field(
        regex_capture(_part, value_expression("([^/]+)$")), meaning=Omitted
    )


# Only the systems this graph can key are read.
links = BiggLinkRows.row_source().where(
    lambda row: any_of(
        row.system.equals("CHEBI"),
        row.system.equals("Human Metabolome Database"),
        row.system.equals("KEGG Compound"),
        row.system.equals("InChI Key"),
        row.system.equals("LipidMaps"),
    )
)


class BiggToChebiRows(Stage(links)):
    options = StageOptions(
        name="bigg_to_chebi_rows",
        definition=Definition(
            grain="one row per metabolite and the chemical identifier it links to",
            identity=("link_key",),
        ),
    )

    link_key = computed_field(links.shape.link_key.append("::chebi"), meaning=Omitted)
    source_symbol = computed_field(
        value_expression("BIGG:").append(links.shape.bigg_id),
        meaning=Omitted,
    )
    canonical_symbol = computed_field(
        value_expression("CHEBI:").append(links.shape.identifier),
        meaning=Omitted,
    )


class BiggToHmdbRows(Stage(links)):
    options = StageOptions(
        name="bigg_to_hmdb_rows",
        definition=Definition(
            grain="one row per metabolite and the metabolome identifier it links to",
            identity=("link_key",),
        ),
    )

    link_key = computed_field(links.shape.link_key.append("::hmdb"), meaning=Omitted)
    source_symbol = computed_field(
        value_expression("BIGG:").append(links.shape.bigg_id),
        meaning=Omitted,
    )
    canonical_symbol = computed_field(
        value_expression("HMDB:").append(links.shape.identifier),
        meaning=Omitted,
    )


class BiggToKeggRows(Stage(links)):
    options = StageOptions(
        name="bigg_to_kegg_rows",
        definition=Definition(
            grain="one row per metabolite and the pathway-system identifier it links to",
            identity=("link_key",),
        ),
    )

    link_key = computed_field(links.shape.link_key.append("::kegg"), meaning=Omitted)
    source_symbol = computed_field(
        value_expression("BIGG:").append(links.shape.bigg_id),
        meaning=Omitted,
    )
    canonical_symbol = computed_field(
        value_expression("KEGG:").append(links.shape.identifier),
        meaning=Omitted,
    )


class BiggToInchikeyRows(Stage(links)):
    options = StageOptions(
        name="bigg_to_inchikey_rows",
        definition=Definition(
            grain="one row per metabolite and the structure key it links to",
            identity=("link_key",),
        ),
    )

    link_key = computed_field(links.shape.link_key.append("::inchi"), meaning=Omitted)
    source_symbol = computed_field(
        value_expression("BIGG:").append(links.shape.bigg_id),
        meaning=Omitted,
    )
    canonical_symbol = computed_field(
        value_expression("INCHIKEY:").append(links.shape.identifier),
        meaning=Omitted,
    )


class BiggToLipidmapsRows(Stage(links)):
    options = StageOptions(
        name="bigg_to_lipidmaps_rows",
        definition=Definition(
            grain="one row per metabolite and the lipid identifier it links to",
            identity=("link_key",),
        ),
    )

    link_key = computed_field(links.shape.link_key.append("::lipidmaps"), meaning=Omitted)
    source_symbol = computed_field(
        value_expression("BIGG:").append(links.shape.bigg_id),
        meaning=Omitted,
    )
    canonical_symbol = computed_field(
        value_expression("LIPIDMAPS:").append(links.shape.identifier),
        meaning=Omitted,
    )
