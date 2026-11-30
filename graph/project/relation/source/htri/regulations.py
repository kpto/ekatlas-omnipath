"""The transcription regulation rows, as the file states them."""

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

from project.asset.htri import Htri


def _text(value: str, absence: str) -> FieldDefinition:
    return FieldDefinition(value, null_meaning=absence)


class HtriRegulations(SourceRelation[Htri]):
    options = SourceRelationOptions(
        name="regulations",
        contract=Contract(
            definition=Definition(
                grain="one row per pair, technique and publication",
                identity=("oid", "technique", "pubmed_id"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the transcription factor and target gene pairs the resource "
                    "records, one row per pair, technique and publication.",
                    limitations=(
                        Limitation(
                            "A row is one publication's evidence for the pair; the same "
                            "pair appears once per technique and publication."
                        ),
                    ),
                ),
            ),
        ),
    )

    oid: Field[str] = field(
        definition=_text(
            "The resource's own identifier for the pair.",
            "The row states no identifier.",
        ),
        meaning=Omitted,
    )
    geneid_tf: Field[str] = field(
        definition=_text(
            "The transcription factor's gene identifier.",
            "The row states no identifier for the transcription factor.",
        ),
        meaning=Omitted,
    )
    symbol_tf: Field[str] = field(
        definition=_text(
            "The transcription factor's gene symbol.",
            "The row states no symbol for the transcription factor.",
        ),
        meaning=Omitted,
    )
    geneid_tg: Field[str] = field(
        definition=_text(
            "The target gene's identifier.",
            "The row states no identifier for the target gene.",
        ),
        meaning=Omitted,
    )
    symbol_tg: Field[str] = field(
        definition=_text(
            "The target gene's symbol.",
            "The row states no symbol for the target gene.",
        ),
        meaning=Omitted,
    )
    technique: Field[str] = field(
        definition=_text(
            "The technique the resource records for the pair.",
            "The row states no technique.",
        ),
        meaning=Omitted,
    )
    pubmed_id: Field[str] = field(
        definition=_text(
            "The publication the resource records for the pair.",
            "The row gives no publication.",
        ),
        meaning=Omitted,
    )
