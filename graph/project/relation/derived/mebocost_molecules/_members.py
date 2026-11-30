"""Project each metabolite-sensor row onto its two molecules."""

from ekatlas import Definition, Omitted, Stage, StageOptions, computed_field, value_expression

from project.relation.source.mebocost.sensors import MebocostSensors


rows = MebocostSensors.row_source()


class MetaboliteRows(Stage(rows)):
    options = StageOptions(
        name="mebocost_metabolite_rows",
        definition=Definition(grain="one row per pair, naming the metabolite", identity=("molecule_key",)),
    )

    molecule_key = computed_field(rows.shape.hmdb_id.alter_rows().drop_null(), meaning=Omitted)
    symbol = computed_field(
        value_expression("HMDB:").append(rows.shape.hmdb_id.alter_rows().drop_null()),
        meaning=Omitted,
    )
    namespace = computed_field(value_expression("HMDB"), meaning=Omitted)


class SensorRows(Stage(rows)):
    options = StageOptions(
        name="mebocost_sensor_rows",
        definition=Definition(grain="one row per pair, naming the sensor", identity=("molecule_key",)),
    )

    molecule_key = computed_field(rows.shape.gene_name.alter_rows().drop_null(), meaning=Omitted)
    symbol = computed_field(
        value_expression("HGNC:").append(rows.shape.gene_name.alter_rows().drop_null()),
        meaning=Omitted,
    )
    namespace = computed_field(value_expression("HGNC"), meaning=Omitted)
