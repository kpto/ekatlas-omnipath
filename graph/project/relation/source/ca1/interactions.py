"""The signalling-relation rows, as the map states them."""

from ekatlas import (
    Contract, Definition, Field, FieldDefinition, Limitation, Meaning, Omitted,
    Purpose, SourceRelation, SourceRelationOptions, field,
)

from project.asset.ca1 import Ca1


def _text(value: str, absence: str) -> FieldDefinition:
    return FieldDefinition(value, null_meaning=absence)


class Ca1InteractionRows(SourceRelation[Ca1]):
    options = SourceRelationOptions(
        name="ca1_interaction_rows",
        contract=Contract(
            definition=Definition(
                grain="one row per relation the map states",
                identity=("source_human", "target_human", "effects", "interaction_type"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the relations the map states, one row per relation with each "
                    "partner's name and accessions, the effect and the kind.",
                    limitations=(
                        Limitation(
                            "A partner the map states without a human accession is "
                            "carried as the map writes it and not read."
                        ),
                    ),
                ),
            ),
        ),
    )

    # The file states no column positions in its header, so the fields are fixed
    # by their position on each row.
    source_name: Field[str] = field(
        definition=_text(
            "The first partner's name, from the first column.",
            "The row states no first name.",
        ),
        meaning=Omitted,
    )
    source_human: Field[str] = field(
        definition=_text(
            "The first partner's human accession.",
            "The row states no human accession.",
        ),
        meaning=Omitted,
    )
    source_mouse: Field[str] = field(
        definition=_text(
            "The first partner's mouse accession.",
            "The row states no mouse accession.",
        ),
        meaning=Omitted,
    )
    source_function: Field[str] = field(
        definition=_text(
            "The function the map states for the first partner.",
            "The row states no function.",
        ),
        meaning=Omitted,
    )
    source_location: Field[str] = field(
        definition=_text(
            "The location the map states for the first partner.",
            "The row states no location.",
        ),
        meaning=Omitted,
    )
    target_name: Field[str] = field(
        definition=_text(
            "The second partner's name.",
            "The row states no second name.",
        ),
        meaning=Omitted,
    )
    target_human: Field[str] = field(
        definition=_text(
            "The second partner's human accession.",
            "The row states no human accession.",
        ),
        meaning=Omitted,
    )
    target_mouse: Field[str] = field(
        definition=_text(
            "The second partner's mouse accession.",
            "The row states no mouse accession.",
        ),
        meaning=Omitted,
    )
    target_function: Field[str] = field(
        definition=_text(
            "The function the map states for the second partner.",
            "The row states no function.",
        ),
        meaning=Omitted,
    )
    target_location: Field[str] = field(
        definition=_text(
            "The location the map states for the second partner.",
            "The row states no location.",
        ),
        meaning=Omitted,
    )
    effects: Field[str] = field(
        definition=_text(
            "The effect the map states.",
            "The row states no effect.",
        ),
        meaning=Omitted,
    )
    interaction_type: Field[str] = field(
        definition=_text(
            "The kind of interaction the map states.",
            "The row states no kind.",
        ),
        meaning=Omitted,
    )
    pubmed_id: Field[str] = field(
        definition=_text(
            "The publication the map cites.",
            "The row cites no publication.",
        ),
        meaning=Omitted,
    )
