"""The metabolite-sensor rows, as the resource states them."""

from ekatlas import (
    Contract, Definition, Field, FieldDefinition, Limitation, Meaning, Omitted,
    Purpose, SourceRelation, SourceRelationOptions, field,
)

from project.asset.mebocost import Mebocost


def _text(value: str, absence: str) -> FieldDefinition:
    return FieldDefinition(value, null_meaning=absence)


class MebocostSensors(SourceRelation[Mebocost]):
    options = SourceRelationOptions(
        name="mebocost_sensors",
        contract=Contract(
            definition=Definition(grain="one row per gene and metabolite", identity=("gene_name", "hmdb_id")),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the metabolite-sensor pairs the resource states, one row per gene and metabolite.",
                    limitations=(Limitation("A row states no affinity."),),
                ),
            ),
        ),
    )

    gene_name: Field[str] = field(
        definition=_text("The sensor's gene symbol.", "The row states none."), meaning=Omitted
    )
    hmdb_id: Field[str] = field(
        definition=_text("The metabolite's identifier.", "The row states none."), meaning=Omitted
    )
