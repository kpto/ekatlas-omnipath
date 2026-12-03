"""The receptor rows, as the pages state them."""

from ekatlas import (
    Contract, Definition, Field, FieldDefinition, Limitation, Meaning, Omitted,
    Purpose, SourceRelation, SourceRelationOptions, field,
)

from project.asset.hpmri import Hpmri


def _text(value: str, absence: str) -> FieldDefinition:
    return FieldDefinition(value, null_meaning=absence)


class HpmriReceptors(SourceRelation[Hpmri]):
    options = SourceRelationOptions(
        name="hpmri_receptors",
        contract=Contract(
            definition=Definition(
                grain="one row per receptor gene the archive states",
                identity=("entrez",),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the receptors the archive states, one row per gene with its "
                    "name and the family the resource places it in.",
                    limitations=(
                        Limitation(
                            "Each page states free text; the fields are taken by "
                            "pattern from that text."
                        ),
                    ),
                ),
            ),
        ),
    )

    gene_key: Field[str] = field(
        name="gene_key",
        definition=_text(
            "The page's own name for the gene.",
            "The page states no name.",
        ),
        meaning=Omitted,
    )
    entrez: Field[str] = field(
        definition=_text(
            "The gene's identifier in the gene system.",
            "The page states no identifier.",
        ),
        meaning=Omitted,
    )
    symbol: Field[str] = field(
        definition=_text(
            "The gene's symbol.",
            "The page states no symbol.",
        ),
        meaning=Omitted,
    )
    family: Field[str] = field(
        definition=_text(
            "The family the resource places the gene in.",
            "The page states no family.",
        ),
        meaning=Omitted,
    )
