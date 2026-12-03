"""The regulon rows, as the serialised object states them."""

from ekatlas import (
    Contract, Definition, Field, FieldDefinition, Limitation, Meaning, Omitted,
    Purpose, SourceRelation, SourceRelationOptions, field,
)

from project.asset.dorothea_git import DorotheaGit


def _text(value: str, absence: str) -> FieldDefinition:
    return FieldDefinition(value, null_meaning=absence)


class DorotheaGitRows(SourceRelation[DorotheaGit]):
    options = SourceRelationOptions(
        name="dorothea_git_rows",
        contract=Contract(
            definition=Definition(
                grain="one row per factor, target, mode and confidence",
                identity=("tf", "target", "mor", "confidence"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the regulon rows the resource states, one row per factor and "
                    "target, with the mode of regulation and the confidence.",
                    limitations=(
                        Limitation(
                            "The mode is the resource's signed number and the "
                            "confidence its letter; the graph reads both as written."
                        ),
                    ),
                ),
            ),
        ),
    )

    tf: Field[str] = field(
        definition=_text(
            "The transcription factor's gene symbol.",
            "The row states no factor.",
        ),
        meaning=Omitted,
    )
    target: Field[str] = field(
        definition=_text(
            "The target gene's symbol.",
            "The row states no target.",
        ),
        meaning=Omitted,
    )
    mor: Field[str] = field(
        definition=_text(
            "The mode of regulation the resource states, as its signed number.",
            "The row states no mode.",
        ),
        meaning=Omitted,
    )
    confidence: Field[str] = field(
        definition=_text(
            "The confidence level the resource states for the pair.",
            "The row states no confidence.",
        ),
        meaning=Omitted,
    )
