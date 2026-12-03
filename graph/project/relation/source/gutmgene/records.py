"""The recorded effects, as the file states them."""

from ekatlas import (
    Contract, Definition, Field, FieldDefinition, Limitation, Meaning, Omitted,
    Purpose, SourceRelation, SourceRelationOptions, field,
)

from project.asset.gutmgene import Gutmgene


def _text(value: str, absence: str) -> FieldDefinition:
    return FieldDefinition(value, null_meaning=absence)


class GutmgeneRows(SourceRelation[Gutmgene]):
    options = SourceRelationOptions(
        name="gutmgene_rows",
        contract=Contract(
            definition=Definition(
                grain="one row per recorded effect the file states",
                identity=("index", "pmid", "gene_id", "gut_microbiota", "alteration"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the effects the resource records, one row per microbe and "
                    "host gene, with the alteration it states and the study it cites.",
                    limitations=(
                        Limitation(
                            "The study index the file states is shared by every effect "
                            "one study records, so a row is keyed by the study and the "
                            "effect together."
                        ),
                    ),
                ),
            ),
        ),
    )

    index: Field[str] = field(
        definition=_text(
            "The study index the file states.",
            "The row states no study index.",
        ),
        meaning=Omitted,
    )
    pmid: Field[str] = field(
        definition=_text(
            "The study's publication identifier.",
            "The row cites no publication.",
        ),
        meaning=Omitted,
    )
    gut_microbiota: Field[str] = field(
        definition=_text(
            "The microbe the file names.",
            "The row names no microbe.",
        ),
        meaning=Omitted,
    )
    gene: Field[str] = field(
        definition=_text(
            "The host gene's symbol as the file states it.",
            "The row names no host gene.",
        ),
        meaning=Omitted,
    )
    gene_id: Field[str] = field(
        definition=_text(
            "The host gene's Entrez identifier.",
            "The row states no host gene identifier.",
        ),
        meaning=Omitted,
    )
    alteration: Field[str] = field(
        definition=_text(
            "The direction of the effect the file states.",
            "The row states no direction.",
        ),
        meaning=Omitted,
    )
    human_mouse: Field[str] = field(
        definition=_text(
            "The host the file states for the effect.",
            "The row states no host.",
        ),
        meaning=Omitted,
    )
