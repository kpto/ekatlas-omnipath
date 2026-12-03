"""The regulatory switch rows, as the file states them."""

from ekatlas import (
    Contract, Definition, Field, FieldDefinition, Limitation, Meaning, Omitted,
    Purpose, SourceRelation, SourceRelationOptions, field,
)

from project.asset.switches_elm import SwitchesElm


def _text(value: str, absence: str) -> FieldDefinition:
    return FieldDefinition(value, null_meaning=absence)


class SwitchesElmRows(SourceRelation[SwitchesElm]):
    options = SourceRelationOptions(
        name="switches_elm_rows",
        contract=Contract(
            definition=Definition(
                grain="one row per regulatory switch the file states",
                identity=("switch_id",),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the regulatory switches the file states, one row per "
                    "switch with the two proteins, its type and mechanism, the "
                    "affected side, the modification and the references.",
                    limitations=(
                        Limitation(
                            "The file states each participant in the resource's own "
                            "prefixed system, read as stated."
                        ),
                    ),
                ),
            ),
        ),
    )

    switch_id: Field[str] = field(
        definition=_text(
            "The resource's identifier for the switch.",
            "The row states no identifier.",
        ),
        meaning=Omitted,
    )
    id_a: Field[str] = field(
        definition=_text(
            "The first participant, in the resource's prefixed system.",
            "The row states no first participant.",
        ),
        meaning=Omitted,
    )
    id_b: Field[str] = field(
        definition=_text(
            "The second participant, in the resource's prefixed system.",
            "The row states no second participant.",
        ),
        meaning=Omitted,
    )
    switch_type: Field[str] = field(
        definition=_text(
            "The kind of switch the resource states.",
            "The row states no switch type.",
        ),
        meaning=Omitted,
    )
    switch_mechanism: Field[str] = field(
        definition=_text(
            "The mechanism the resource states for the switch.",
            "The row states no mechanism.",
        ),
        meaning=Omitted,
    )
    affected_interactor: Field[str] = field(
        definition=_text(
            "The side the switch affects.",
            "The row states no affected side.",
        ),
        meaning=Omitted,
    )
    modification: Field[str] = field(
        definition=_text(
            "The modification the resource states for the switch.",
            "The row states no modification.",
        ),
        meaning=Omitted,
    )
    pmid: Field[str] = field(
        definition=_text(
            "The publications the resource cites for the switch.",
            "The row cites no publication.",
        ),
        meaning=Omitted,
    )
