"""The cross-reference rows, as the authority states them."""

from ekatlas import (
    Contract, Definition, Field, FieldDefinition, Limitation, Meaning, Omitted,
    Purpose, SourceRelation, SourceRelationOptions, field,
)

from project.asset.ipi import Ipi


def _text(value: str, absence: str) -> FieldDefinition:
    return FieldDefinition(value, null_meaning=absence)


class IpiMapping(SourceRelation[Ipi]):
    options = SourceRelationOptions(
        name="ipi_mapping",
        contract=Contract(
            definition=Definition(
                grain="one row per identifier and the accession it maps to",
                identity=("ipi",),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the authority's cross-reference rows, one row per identifier, "
                    "with the accession it resolves to.",
                    limitations=(
                        Limitation(
                            "A row states the authority's own mapping; the graph reads "
                            "the pair and no confidence.",
                        ),
                    ),
                ),
            ),
        ),
    )

    ipi: Field[str] = field(
        definition=_text(
            "The interaction-partner identifier.",
            "The row states no identifier.",
        ),
        meaning=Omitted,
    )
    uniprot: Field[str] = field(
        definition=_text(
            "The UniProt accession it maps to.",
            "The row states no accession.",
        ),
        meaning=Omitted,
    )
