"""The predicted-complex rows, as the file states them."""

from ekatlas import (
    Contract, Definition, Field, FieldDefinition, Limitation, Meaning, Omitted,
    Purpose, SourceRelation, SourceRelationOptions, field,
)

from project.asset.compleat import Compleat


def _text(value: str, absence: str) -> FieldDefinition:
    return FieldDefinition(value, null_meaning=absence)


class CompleatRows(SourceRelation[Compleat]):
    options = SourceRelationOptions(
        name="compleat_rows",
        contract=Contract(
            definition=Definition(
                grain="one row per predicted complex",
                identity=("complex_id",),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the predicted complexes the resource states by their "
                    "positions, one row per complex, with its name and the genes it "
                    "lists.",
                    limitations=(
                        Limitation(
                            "The file states no header, so the fields are fixed by "
                            "position.",
                        ),
                    ),
                ),
            ),
        ),
    )

    complex_id: Field[str] = field(
        name="complex_id",
        definition=_text(
            "The resource's own identifier for the complex.",
            "The row states no identifier.",
        ),
        meaning=Omitted,
    )
    size: Field[str] = field(
        definition=_text(
            "The number of subunits the resource states.",
            "The row states no size.",
        ),
        meaning=Omitted,
    )
    basis: Field[str] = field(
        definition=_text(
            "How the resource derived the complex.",
            "The row states no basis.",
        ),
        meaning=Omitted,
    )
    name: Field[str] = field(
        definition=_text(
            "The complex's name.",
            "The row states no name.",
        ),
        meaning=Omitted,
    )
    terms: Field[str] = field(
        definition=_text(
            "The functional terms the resource assigns, as it joins them.",
            "The row states no term.",
        ),
        meaning=Omitted,
    )
    spare_a: Field[str] = field(
        name="spare_a",
        definition=_text(
            "An extra column the resource states.",
            "The row states none.",
        ),
        meaning=Omitted,
    )
    method: Field[str] = field(
        definition=_text(
            "The method the resource states.",
            "The row states no method.",
        ),
        meaning=Omitted,
    )
    spare_b: Field[str] = field(
        name="spare_b",
        definition=_text(
            "An extra column the resource states.",
            "The row states none.",
        ),
        meaning=Omitted,
    )
    provenance: Field[str] = field(
        definition=_text(
            "The source description the resource states.",
            "The row states no description.",
        ),
        meaning=Omitted,
    )
    species: Field[str] = field(
        definition=_text(
            "The organisms the resource states.",
            "The row states no organism.",
        ),
        meaning=Omitted,
    )
    spare_c: Field[str] = field(
        name="spare_c",
        definition=_text(
            "An extra column the resource states.",
            "The row states none.",
        ),
        meaning=Omitted,
    )
    members: Field[str] = field(
        definition=_text(
            "The gene identifiers the resource lists, as it separates them.",
            "The row lists no gene.",
        ),
        meaning=Omitted,
    )
