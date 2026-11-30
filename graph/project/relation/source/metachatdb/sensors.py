"""The metabolite-sensor rows, as the resource states them."""

from ekatlas import (
    Contract, Definition, Field, FieldDefinition, Limitation, Meaning, Omitted,
    Purpose, SourceRelation, SourceRelationOptions, field,
)

from project.asset.metachatdb import Metachatdb


def _text(value: str, absence: str) -> FieldDefinition:
    return FieldDefinition(value, null_meaning=absence)


class MetachatdbSensors(SourceRelation[Metachatdb]):
    options = SourceRelationOptions(
        name="metabolite_sensors",
        contract=Contract(
            definition=Definition(
                grain="one row per gene and metabolite",
                identity=("sensor_gene", "hmdb_id"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the metabolite-sensor pairs the resource states, one row per "
                    "gene and metabolite.",
                    limitations=(Limitation("A row states no affinity."),),
                ),
            ),
        ),
    )

    sensor_gene: Field[str] = field(
        definition=_text("The sensor's gene symbol.", "The row states no sensor."), meaning=Omitted
    )
    sensor_name: Field[str] = field(
        definition=_text("The sensor's protein name.", "The row states no name."), meaning=Omitted
    )
    sensor_type: Field[str] = field(
        definition=_text("The sensor's kind.", "The row states no kind."), meaning=Omitted
    )
    hmdb_id: Field[str] = field(
        definition=_text("The metabolite's identifier.", "The row states no identifier."), meaning=Omitted
    )
    metabolite_name: Field[str] = field(
        definition=_text("The metabolite's name.", "The row states no name."), meaning=Omitted
    )
