"""The mouse interactor rows, as the complex documents state them."""

from ekatlas import (
    Contract, Definition, Field, FieldDefinition, Limitation, Meaning, Omitted,
    Purpose, SourceRelation, SourceRelationOptions, field,
)

from project.asset.complex_portal_mouse import ComplexPortalMouse


def _text(value: str, absence: str) -> FieldDefinition:
    return FieldDefinition(value, null_meaning=absence)


class ComplexPortalMouseInteractorRows(SourceRelation[ComplexPortalMouse]):
    options = SourceRelationOptions(
        name="complex_portal_mouse_interactor_rows",
        contract=Contract(
            definition=Definition(
                grain="one row per interactor of one mouse complex document",
                identity=("source_file", "id"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the interactors each mouse complex document states, one row "
                    "per interactor with the document it sits in, its local identifier "
                    "and its primary accession.",
                    limitations=(
                        Limitation(
                            "The interactor's identifier is local to its document, so "
                            "the row is keyed by the document as well."
                        ),
                    ),
                ),
            ),
        ),
    )

    source_file: Field[str] = field(
        definition=_text(
            "The complex document the row was read from.",
            "The row states no document.",
        ),
        meaning=Omitted,
    )
    id: Field[str] = field(
        definition=_text(
            "The interactor's identifier, local to its document.",
            "The row states no identifier.",
        ),
        meaning=Omitted,
    )
    uniprot: Field[str] = field(
        definition=_text(
            "The interactor's primary accession.",
            "The row states no accession.",
        ),
        meaning=Omitted,
    )
    taxid: Field[str] = field(
        definition=_text(
            "The organism's taxonomy identifier.",
            "The row states no organism.",
        ),
        meaning=Omitted,
    )
