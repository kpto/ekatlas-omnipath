"""The catalysis rows, as the export states them."""

from ekatlas import (
    Contract, Definition, Field, FieldDefinition, Limitation, Meaning, Omitted,
    Purpose, SourceRelation, SourceRelationOptions, field,
)

from project.asset.phosphosite_catalysis import PhosphositeCatalysis


def _text(value: str, absence: str) -> FieldDefinition:
    return FieldDefinition(value, null_meaning=absence)


class PhosphositeCatalysisRows(SourceRelation[PhosphositeCatalysis]):
    options = SourceRelationOptions(
        name="phosphosite_catalysis_rows",
        contract=Contract(
            definition=Definition(
                grain="one row per catalysis element the export states",
                identity=("ID",),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the catalyses the export states, one row per element with the "
                    "controlling and controlled molecules named by reference.",
                    limitations=(
                        Limitation(
                            "The export names a molecule either inline or by a reference "
                            "to a shared definition, so each endpoint supplies two "
                            "columns of which one is filled."
                        ),
                    ),
                ),
            ),
        ),
    )

    id: Field[str] = field(
        name="ID",
        definition=_text(
            "The catalysis's local identifier in the export.",
            "The element states no identifier.",
        ),
        meaning=Omitted,
    )
    controller_ref: Field[str] = field(
        definition=_text(
            "The reference the element gives for the controlling molecule.",
            "The controlling molecule is stated inline.",
        ),
        meaning=Omitted,
    )
    controller_inline: Field[str] = field(
        definition=_text(
            "The controlling molecule's local identifier, where the element states it "
            "inline.",
            "The controlling molecule is stated by reference.",
        ),
        meaning=Omitted,
    )
    substrate_ref: Field[str] = field(
        definition=_text(
            "The reference the element gives for the controlled molecule.",
            "The controlled molecule is stated inline.",
        ),
        meaning=Omitted,
    )
    substrate_inline: Field[str] = field(
        definition=_text(
            "The controlled molecule's local identifier, where the element states it "
            "inline.",
            "The controlled molecule is stated by reference.",
        ),
        meaning=Omitted,
    )
