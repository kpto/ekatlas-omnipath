"""The regulation rows, as the file states them."""

from ekatlas import (
    Contract,
    Definition,
    Field,
    FieldDefinition,
    Limitation,
    Meaning,
    Omitted,
    Purpose,
    SourceRelation,
    SourceRelationOptions,
    field,
)

from project.asset.transmir import Transmir

def _text(value: str, absence: str) -> FieldDefinition:
    return FieldDefinition(value, null_meaning=absence)


class TransmirPairs(SourceRelation[Transmir]):
    options = SourceRelationOptions(
        name="transmir_pairs",
        contract=Contract(
            definition=Definition(
                grain=(
                    "one row per transcription factor, microRNA, effect and "
                    "publication"
                ),
                identity=("tf_symbol", "mirna_symbol", "action_mode", "pmid"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the transcription factor to microRNA regulations the "
                    "resource states, one row per factor, microRNA, effect and "
                    "publication.",
                    limitations=(
                        Limitation(
                            "The file states no header; the nine fields are fixed by "
                            "their position in the row."
                        ),
                    ),
                ),
            ),
        ),
    )

    # The file states no header, so the nine fields are fixed by position.
    tf_symbol: Field[str] = field(
        definition=_text(
            "The transcription factor's gene symbol, from the first column.",
            "The row states no transcription factor.",
        ),
        meaning=Omitted,
    )
    mirna_symbol: Field[str] = field(
        definition=_text(
            "The microRNA's name as the resource writes it, from the second column.",
            "The row states no microRNA.",
        ),
        meaning=Omitted,
    )
    not_stated_first: Field[str] = field(
        definition=_text(
            "A column the file fills with 'n/a' on every row.",
            "The row states nothing here.",
        ),
        meaning=Omitted,
    )
    not_stated_second: Field[str] = field(
        definition=_text(
            "A column the file fills with 'n/a' on every row.",
            "The row states nothing here.",
        ),
        meaning=Omitted,
    )
    action_mode: Field[str] = field(
        definition=_text(
            "The effect the resource reports for the regulation, in its own words.",
            "The row reports no effect.",
        ),
        meaning=Omitted,
    )
    pmid: Field[str] = field(
        definition=_text(
            "The publication identifier the resource cites.",
            "The row cites no publication.",
        ),
        meaning=Omitted,
    )
    evidence_type: Field[str] = field(
        definition=_text(
            "The kind of evidence the resource records, which this file states as "
            "'literature' on every row.",
            "The row states no evidence kind.",
        ),
        meaning=Omitted,
    )
    not_stated_third: Field[str] = field(
        definition=_text(
            "A column the file fills with 'n/a' on every row.",
            "The row states nothing here.",
        ),
        meaning=Omitted,
    )
    organism: Field[str] = field(
        definition=_text(
            "The organism the resource records for the regulation.",
            "The row records no organism.",
        ),
        meaning=Omitted,
    )
