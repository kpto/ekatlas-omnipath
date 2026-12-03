"""The predicted-complex rows, as the workbook states them."""

from ekatlas import (
    Contract, Definition, Field, FieldDefinition, Limitation, Meaning, Omitted,
    Purpose, SourceRelation, SourceRelationOptions, field,
)

from project.asset.havugimana import Havugimana


def _text(value: str, absence: str) -> FieldDefinition:
    return FieldDefinition(value, null_meaning=absence)


class HavugimanaRows(SourceRelation[Havugimana]):
    options = SourceRelationOptions(
        name="havugimana_rows",
        contract=Contract(
            definition=Definition(
                grain="one row per predicted complex",
                identity=("predicted_complex",),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the predicted complexes the resource states, one row per "
                    "complex, with its size and the subunits it lists.",
                    limitations=(
                        Limitation(
                            "A row is the resource's own prediction; it states no "
                            "confidence and no method beyond the resource's."
                        ),
                    ),
                ),
            ),
        ),
    )

    predicted_complex: Field[str] = field(
        name="predicted_complex",
        definition=_text(
            "The resource's own identifier for the complex.",
            "The row states no identifier.",
        ),
        meaning=Omitted,
    )
    size_of_subunits: Field[str] = field(
        name="size_of_subunits",
        definition=_text(
            "The number of subunits the resource states.",
            "The row states no size.",
        ),
        meaning=Omitted,
    )
    co_complex_membership_uniprotkb_ac: Field[str] = field(
        name="co_complex_membership_uniprotkb_ac",
        definition=_text(
            "The accessions the resource lists, as it joins them.",
            "The row lists no accession.",
        ),
        meaning=Omitted,
    )
