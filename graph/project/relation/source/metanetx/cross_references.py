"""The reconciliation rows, as the file states them."""

from ekatlas import (
    Contract, Definition, Field, FieldDefinition, Limitation, Meaning, Omitted,
    Purpose, SourceRelation, SourceRelationOptions, field,
)

from project.asset.metanetx import Metanetx


def _text(value: str, absence: str) -> FieldDefinition:
    return FieldDefinition(value, null_meaning=absence)


class MetanetxCrossReferences(SourceRelation[Metanetx]):
    options = SourceRelationOptions(
        name="metanetx_cross_references",
        contract=Contract(
            definition=Definition(
                grain="one row per source-system identifier the file reconciles",
                identity=("external",),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the identifier pairs the file states, one row per identifier "
                    "with the source system's identifier and the hub's identifier.",
                    limitations=(
                        Limitation(
                            "The file states no field header, so the fields are fixed "
                            "by their position."
                        ),
                    ),
                ),
            ),
        ),
    )

    external: Field[str] = field(
        definition=_text(
            "The identifier in the source system, with its system prefix.",
            "The row states no identifier.",
        ),
        meaning=Omitted,
    )
    mnx: Field[str] = field(
        definition=_text(
            "The hub's identifier.",
            "The row states no hub identifier.",
        ),
        meaning=Omitted,
    )
    name: Field[str] = field(
        definition=_text(
            "The name the hub states.",
            "The row states no name.",
        ),
        meaning=Omitted,
    )
