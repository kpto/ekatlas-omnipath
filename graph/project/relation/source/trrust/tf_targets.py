"""The transcription factor target rows, as the file states them."""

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

from project.asset.trrust import Trrust


def _text(value: str, absence: str) -> FieldDefinition:
    return FieldDefinition(value, null_meaning=absence)


class TrrustTargets(SourceRelation[Trrust]):
    options = SourceRelationOptions(
        name="tf_targets",
        contract=Contract(
            definition=Definition(
                grain="one row per regulator, target, direction and publication",
                identity=("regulator", "target", "direction", "pubmed_id"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the regulation rows the resource states, one row per pair, "
                    "direction and publication.",
                    limitations=(
                        Limitation(
                            "A row is the resource's own curation of one or more "
                            "publications; it states no mechanism and no cell type."
                        ),
                    ),
                ),
            ),
        ),
    )

    # The file states no header, so the fields are fixed by position.
    regulator: Field[str] = field(
        definition=_text(
            "The regulator's gene symbol.",
            "The row states no regulator.",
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
    direction: Field[str] = field(
        definition=_text(
            "The direction the resource states for the pair.",
            "The row states no direction.",
        ),
        meaning=Omitted,
    )
    pubmed_id: Field[str] = field(
        definition=_text(
            "The publications the row cites, as the resource joins them.",
            "The row cites no publication.",
        ),
        meaning=Omitted,
    )
