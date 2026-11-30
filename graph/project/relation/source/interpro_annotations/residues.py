"""The annotation rows, as the table states them."""

from ekatlas import (
    Contract, Definition, Field, FieldDefinition, Limitation, Meaning, Omitted,
    Purpose, SourceRelation, SourceRelationOptions, field,
)

from project.asset.interpro_annotations import InterproAnnotations


def _text(value: str, absence: str) -> FieldDefinition:
    return FieldDefinition(value, null_meaning=absence)


class InterproAnnotationRows(SourceRelation[InterproAnnotations]):
    options = SourceRelationOptions(
        name="interpro_annotations",
        contract=Contract(
            definition=Definition(
                grain="one row per protein region and entry",
                identity=("uniprot", "interpro", "start", "end"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the region-and-entry rows the table states, one row per region.",
                    limitations=(Limitation("A row states no evidence code."),),
                ),
            ),
        ),
    )

    uniprot: Field[str] = field(
        definition=_text("The protein's accession.", "The row states none."), meaning=Omitted
    )
    interpro: Field[str] = field(
        definition=_text("The entry's identifier.", "The row states none."), meaning=Omitted
    )
    organism: Field[str] = field(
        definition=_text("The organism the row states.", "The row states none."), meaning=Omitted
    )
    start: Field[str] = field(
        definition=_text("The region's first position.", "The row states none."), meaning=Omitted
    )
    end: Field[str] = field(
        definition=_text("The region's last position.", "The row states none."), meaning=Omitted
    )
