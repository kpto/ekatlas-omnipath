"""The protein-classification rows, as the workbook states them."""

from ekatlas import (
    Contract, Definition, Field, FieldDefinition, Limitation, Meaning, Omitted,
    Purpose, SourceRelation, SourceRelationOptions, field,
)

from project.asset.almen2009 import Almen2009


def _text(value: str, absence: str) -> FieldDefinition:
    return FieldDefinition(value, null_meaning=absence)


class Almen2009Rows(SourceRelation[Almen2009]):
    options = SourceRelationOptions(
        name="almen2009_rows",
        contract=Contract(
            definition=Definition(
                grain="one row per protein",
                identity=("ipi_accession",),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the protein rows the resource states, one row per protein, "
                    "with the class it assigns.",
                    limitations=(
                        Limitation(
                            "A row is the resource's own classification; it states no "
                            "evidence and no method.",
                        ),
                    ),
                ),
            ),
        ),
    )

    ipi_accession: Field[str] = field(
        name="ipi_accession",
        definition=_text(
            "The protein's identifier.",
            "The row states no identifier.",
        ),
        meaning=Omitted,
    )
    main_class: Field[str] = field(
        name="main_class",
        definition=_text(
            "The main class the resource assigns.",
            "The row states no class.",
        ),
        meaning=Omitted,
    )
    classification: Field[str] = field(
        definition=_text(
            "The resource's numeric class code.",
            "The row states no code.",
        ),
        meaning=Omitted,
    )
    ipi_description: Field[str] = field(
        name="ipi_description",
        definition=_text(
            "The description the resource writes for the protein.",
            "The row states no description.",
        ),
        meaning=Omitted,
    )
