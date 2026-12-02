"""The identity links a lipid resource states, one row per cross-reference."""

from ekatlas import (
    Definition,
    Omitted,
    Stage,
    StageOptions,
    computed_field,
    value_expression,
)

from project.expression.regex_capture import regex_capture
from project.relation.source.swisslipids.lipids import SwisslipidsLipids


lipids = SwisslipidsLipids.row_source()

# The resource writes its InChI keys prefixed, as 'InChIKey=...'.
_INCHI_KEY = value_expression("^InChIKey=(.+)$")


class SwisslipidsToChebiRows(Stage(lipids)):
    options = StageOptions(
        name="swisslipids_to_chebi_rows",
        definition=Definition(
            grain="one row per lipid and CHEBI identifier it carries",
            identity=("link_key",),
        ),
    )

    link_key = computed_field(
        lipids.shape.lipid_id.alter_rows().drop_null()
        .append("::")
        .append(lipids.shape.chebi.alter_rows().drop_null()),
        meaning=Omitted,
    )
    source_symbol = computed_field(
        lipids.shape.lipid_id.alter_rows().drop_null(), meaning=Omitted
    )
    canonical_symbol = computed_field(
        value_expression("CHEBI:").append(lipids.shape.chebi.alter_rows().drop_null()),
        meaning=Omitted,
    )


class SwisslipidsToLipidmapsRows(Stage(lipids)):
    options = StageOptions(
        name="swisslipids_to_lipidmaps_rows",
        definition=Definition(
            grain="one row per lipid and LIPID MAPS identifier it carries",
            identity=("link_key",),
        ),
    )

    link_key = computed_field(
        lipids.shape.lipid_id.alter_rows().drop_null()
        .append("::")
        .append(lipids.shape.lipid_maps.alter_rows().drop_null()),
        meaning=Omitted,
    )
    source_symbol = computed_field(
        lipids.shape.lipid_id.alter_rows().drop_null(), meaning=Omitted
    )
    canonical_symbol = computed_field(
        value_expression("LIPIDMAPS:").append(
            lipids.shape.lipid_maps.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )


class SwisslipidsToHmdbRows(Stage(lipids)):
    options = StageOptions(
        name="swisslipids_to_hmdb_rows",
        definition=Definition(
            grain="one row per lipid and HMDB identifier it carries",
            identity=("link_key",),
        ),
    )

    link_key = computed_field(
        lipids.shape.lipid_id.alter_rows().drop_null()
        .append("::")
        .append(lipids.shape.hmdb.alter_rows().drop_null()),
        meaning=Omitted,
    )
    source_symbol = computed_field(
        lipids.shape.lipid_id.alter_rows().drop_null(), meaning=Omitted
    )
    canonical_symbol = computed_field(
        value_expression("HMDB:").append(lipids.shape.hmdb.alter_rows().drop_null()),
        meaning=Omitted,
    )


class SwisslipidsToInchikeyRows(Stage(lipids)):
    options = StageOptions(
        name="swisslipids_to_inchikey_rows",
        definition=Definition(
            grain="one row per lipid and InChI key it carries",
            identity=("link_key",),
        ),
    )

    link_key = computed_field(
        lipids.shape.lipid_id.alter_rows().drop_null()
        .append("::")
        .append(
            regex_capture(lipids.shape.inchi_key.alter_rows().drop_null(), _INCHI_KEY)
        ),
        meaning=Omitted,
    )
    source_symbol = computed_field(
        lipids.shape.lipid_id.alter_rows().drop_null(), meaning=Omitted
    )
    canonical_symbol = computed_field(
        value_expression("INCHIKEY:").append(
            regex_capture(lipids.shape.inchi_key.alter_rows().drop_null(), _INCHI_KEY)
        ),
        meaning=Omitted,
    )
