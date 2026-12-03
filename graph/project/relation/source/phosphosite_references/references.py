"""The protein-reference rows, as the export states them."""

from ekatlas import (
    Contract, Definition, Field, FieldDefinition, Limitation, Meaning, Omitted,
    Purpose, SourceRelation, SourceRelationOptions, field,
)

from project.asset.phosphosite_references import PhosphositeReferences


def _text(value: str, absence: str) -> FieldDefinition:
    return FieldDefinition(value, null_meaning=absence)


class PhosphositeReferenceRows(SourceRelation[PhosphositeReferences]):
    options = SourceRelationOptions(
        name="phosphosite_reference_rows",
        contract=Contract(
            definition=Definition(
                grain="one row per protein-reference element the export states",
                identity=("ID",),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the protein references the export states, one row per element "
                    "with its local identifier and the accession it gives.",
                    limitations=(
                        Limitation(
                            "The export repeats a reference where it is used, so a "
                            "reference supplies several rows with the same value."
                        ),
                    ),
                ),
            ),
        ),
    )

    id: Field[str] = field(
        name="ID",
        definition=_text(
            "The reference's local identifier in the export.",
            "The element states no identifier.",
        ),
        meaning=Omitted,
    )
    uniprot: Field[str] = field(
        definition=_text(
            "The accession the reference states.",
            "The element states no accession.",
        ),
        meaning=Omitted,
    )
