"""The interactor rows, as the export states them."""

from ekatlas import (
    Contract, Definition, Field, FieldDefinition, Limitation, Meaning, Omitted,
    Purpose, SourceRelation, SourceRelationOptions, field,
)

from project.asset.netpath_psimi_interactors import NetPathInteractors


def _text(value: str, absence: str) -> FieldDefinition:
    return FieldDefinition(value, null_meaning=absence)


class NetPathInteractorRows(SourceRelation[NetPathInteractors]):
    options = SourceRelationOptions(
        name="netpath_interactor_rows",
        contract=Contract(
            definition=Definition(
                grain="one row per interactor element of one pathway entry",
                identity=("source_file", "entry", "id"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the interactors the export names, one row per element, with "
                    "the entry it sits in so its local identifier can be resolved.",
                    limitations=(
                        Limitation(
                            "The identifier is local to the entry, so the row is keyed "
                            "by the entry as well."
                        ),
                    ),
                ),
            ),
        ),
    )

    source_file: Field[str] = field(
        definition=_text(
            "The pathway document the row was read from.",
            "The row names no document.",
        ),
        meaning=Omitted,
    )
    entry: Field[str] = field(
        definition=_text(
            "The one-based occurrence of the entry the row sits in.",
            "The row sits in no entry.",
        ),
        meaning=Omitted,
    )
    id: Field[str] = field(
        definition=_text(
            "The identifier the entry assigns the interactor.",
            "The row states no identifier.",
        ),
        meaning=Omitted,
    )
    short_label: Field[str] = field(
        definition=_text(
            "The name the export states for the interactor.",
            "The row states no name.",
        ),
        meaning=Omitted,
    )
    primary_db: Field[str] = field(
        definition=_text(
            "The database the interactor's primary reference names.",
            "The row states no reference.",
        ),
        meaning=Omitted,
    )
    primary_id: Field[str] = field(
        definition=_text(
            "The identifier the primary reference states.",
            "The reference states no identifier.",
        ),
        meaning=Omitted,
    )
    taxid: Field[str] = field(
        definition=_text(
            "The organism the export states for the interactor.",
            "The row states no organism.",
        ),
        meaning=Omitted,
    )
