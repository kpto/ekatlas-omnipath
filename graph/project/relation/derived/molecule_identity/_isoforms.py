"""The variant accessions a sequence container states, read as identity links."""

from ekatlas import (
    Definition,
    Omitted,
    Stage,
    StageOptions,
    computed_field,
    value_expression,
)

from project.expression.regex_capture import regex_capture
from project.relation.source.unip_iso.headers import VariantHeaderRows


headers = VariantHeaderRows.row_source()

# A header states the accession between the first bars, and a variant's
# accession carries the entry's accession and its number after a hyphen.
_accession = regex_capture(
    headers.shape.header.alter_rows().drop_null(),
    value_expression("^>[^|]+\\|([^|]+)\\|"),
)


class VariantAccessionToEntryRows(Stage(headers.where(lambda row: regex_capture(row.header.alter_rows().drop_null(), value_expression("^>[^|]+\\|([^|]+)\\|")).equals("").not_()))):
    options = StageOptions(
        name="variant_accession_to_entry_rows",
        definition=Definition(
            grain="one row per variant record and the entry it belongs to",
            identity=("link_key",),
        ),
    )

    link_key = computed_field(
        regex_capture(
            headers.shape.header.alter_rows().drop_null(),
            value_expression("^>[^|]+\\|([^|]+)\\|"),
        )
        .append("::")
        .append(
            regex_capture(
                regex_capture(
                    headers.shape.header.alter_rows().drop_null(),
                    value_expression("^>[^|]+\\|([^|]+)\\|"),
                ),
                value_expression("^([^-]+)-"),
            )
        ),
        meaning=Omitted,
    )
    source_symbol = computed_field(
        value_expression("UNIPROT:").append(
            regex_capture(
                headers.shape.header.alter_rows().drop_null(),
                value_expression("^>[^|]+\\|([^|]+)\\|"),
            )
        ),
        meaning=Omitted,
    )
    canonical_symbol = computed_field(
        value_expression("UNIPROT:").append(
            regex_capture(
                regex_capture(
                    headers.shape.header.alter_rows().drop_null(),
                    value_expression("^>[^|]+\\|([^|]+)\\|"),
                ),
                value_expression("^([^-]+)-"),
            )
        ),
        meaning=Omitted,
    )
