"""The interaction rows, as the map states them."""

from ekatlas import (
    Contract, Definition, Field, FieldDefinition, Limitation, Meaning, Omitted,
    Purpose, SourceRelation, SourceRelationOptions, field,
)

from project.asset.alzpathway import Alzpathway


def _text(value: str, absence: str) -> FieldDefinition:
    return FieldDefinition(value, null_meaning=absence)


class AlzpathwayRows(SourceRelation[Alzpathway]):
    options = SourceRelationOptions(
        name="alzpathway_rows",
        contract=Contract(
            definition=Definition(
                grain="one row per interacting pair the map records",
                identity=("source_accession", "target_accession", "references"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the interaction rows the map states, one row per pair, with "
                    "the participants' accessions, the kind and the references.",
                    limitations=(
                        Limitation(
                            "The file states no header, so the fields are fixed by "
                            "position.",
                        ),
                    ),
                ),
            ),
        ),
    )

    source_accession: Field[str] = field(
        name="source_accession",
        definition=_text(
            "The first participant's accession.",
            "The row states no first accession.",
        ),
        meaning=Omitted,
    )
    target_accession: Field[str] = field(
        name="target_accession",
        definition=_text(
            "The second participant's accession.",
            "The row states no second accession.",
        ),
        meaning=Omitted,
    )
    source_namespace: Field[str] = field(
        name="source_namespace",
        definition=_text(
            "The system the first participant is stated in.",
            "The row states no system.",
        ),
        meaning=Omitted,
    )
    target_namespace: Field[str] = field(
        name="target_namespace",
        definition=_text(
            "The system the second participant is stated in.",
            "The row states no system.",
        ),
        meaning=Omitted,
    )
    source_symbol: Field[str] = field(
        name="source_symbol",
        definition=_text(
            "The first participant's symbol.",
            "The row states no symbol.",
        ),
        meaning=Omitted,
    )
    target_symbol: Field[str] = field(
        name="target_symbol",
        definition=_text(
            "The second participant's symbol.",
            "The row states no symbol.",
        ),
        meaning=Omitted,
    )
    flag: Field[str] = field(
        definition=_text(
            "The flag the map states.",
            "The row states no flag.",
        ),
        meaning=Omitted,
    )
    interaction_kind: Field[str] = field(
        name="interaction_kind",
        definition=_text(
            "The kind the map states for the pair.",
            "The row states no kind.",
        ),
        meaning=Omitted,
    )
    references: Field[str] = field(
        definition=_text(
            "The publications the map cites, as it joins them.",
            "The row cites no publication.",
        ),
        meaning=Omitted,
    )
