"""The reaction-participant rows, as the file states them."""

from ekatlas import (
    Contract, Definition, Field, FieldDefinition, Limitation, Meaning, Omitted,
    Purpose, SourceRelation, SourceRelationOptions, field,
)

from project.asset.rhea import Rhea


def _text(value: str, absence: str) -> FieldDefinition:
    return FieldDefinition(value, null_meaning=absence)


class RheaLinks(SourceRelation[Rhea]):
    options = SourceRelationOptions(
        name="rhea_links",
        contract=Contract(
            definition=Definition(
                grain="one row per reaction and participant the file states",
                identity=("rhea_id", "direction", "id"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the reaction participants the file states, one row per "
                    "reaction and participant, with the reaction's identifier and "
                    "direction and the participant's accession.",
                    limitations=(
                        Limitation(
                            "A reaction states one direction per row; the same "
                            "participant may appear under several reaction identifiers "
                            "that share a master identifier."
                        ),
                    ),
                ),
            ),
        ),
    )

    rhea_id: Field[str] = field(
        definition=_text(
            "The reaction's identifier.",
            "The row states no reaction identifier.",
        ),
        meaning=Omitted,
    )
    direction: Field[str] = field(
        definition=_text(
            "The direction the reaction states.",
            "The row states no direction.",
        ),
        meaning=Omitted,
    )
    master_id: Field[str] = field(
        definition=_text(
            "The reaction's master identifier, shared by its direction variants.",
            "The row states no master identifier.",
        ),
        meaning=Omitted,
    )
    id: Field[str] = field(
        definition=_text(
            "The participant's accession.",
            "The row states no accession.",
        ),
        meaning=Omitted,
    )
