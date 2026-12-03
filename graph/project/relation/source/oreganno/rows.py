"""The regulatory-element rows, as the file states them."""

from ekatlas import (
    Contract, Definition, Field, FieldDefinition, Limitation, Meaning, Omitted,
    Purpose, SourceRelation, SourceRelationOptions, field,
)

from project.asset.oreganno import Oreganno


def _text(value: str, absence: str) -> FieldDefinition:
    return FieldDefinition(value, null_meaning=absence)


class OregannoRows(SourceRelation[Oreganno]):
    options = SourceRelationOptions(
        name="oreganno_rows",
        contract=Contract(
            definition=Definition(
                grain="one row per regulatory element and genome build",
                identity=("oreganno_id", "build"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the regulatory elements the file states, one row per element "
                    "with the gene it is associated with, its type, its species and the "
                    "publication.",
                    limitations=(
                        Limitation(
                            "The resource states an element once per genome build, so "
                            "the same element supplies several rows."
                        ),
                    ),
                ),
            ),
        ),
    )

    oreganno_id: Field[str] = field(
        definition=_text(
            "The element's identifier.",
            "The row states no identifier.",
        ),
        meaning=Omitted,
    )
    species: Field[str] = field(
        definition=_text(
            "The species the element is stated in.",
            "The row states no species.",
        ),
        meaning=Omitted,
    )
    type: Field[str] = field(
        definition=_text(
            "The element's type.",
            "The row states no type.",
        ),
        meaning=Omitted,
    )
    gene_symbol: Field[str] = field(
        definition=_text(
            "The symbol of the gene the element is associated with.",
            "The row states no gene.",
        ),
        meaning=Omitted,
    )
    gene_id: Field[str] = field(
        definition=_text(
            "The identifier of the gene the element is associated with.",
            "The row states no gene identifier.",
        ),
        meaning=Omitted,
    )
    pmid: Field[str] = field(
        definition=_text(
            "The publication the element is stated with.",
            "The row cites no publication.",
        ),
        meaning=Omitted,
    )
    build: Field[str] = field(
        definition=_text(
            "The genome build the row is stated for.",
            "The row states no build.",
        ),
        meaning=Omitted,
    )
