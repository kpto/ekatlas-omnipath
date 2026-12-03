"""The chemical-set lines, as the file states them."""

from ekatlas import (
    Contract, Definition, Field, FieldDefinition, Limitation, Meaning, Omitted,
    Purpose, SourceRelation, SourceRelationOptions, field,
)

from project.asset.pfocr import Pfocr


def _text(value: str, absence: str) -> FieldDefinition:
    return FieldDefinition(value, null_meaning=absence)


class PfocrChemicalSets(SourceRelation[Pfocr]):
    options = SourceRelationOptions(
        name="pfocr_chemical_sets",
        contract=Contract(
            definition=Definition(
                grain="one row per figure the file states",
                identity=("set_id",),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the chemical sets the file states, one row per figure with "
                    "its identifier, description and chemical list.",
                    limitations=(
                        Limitation(
                            "A row's chemical list is one text value in the file's "
                            "order; the graph expands it in a relation, not here."
                        ),
                    ),
                ),
            ),
        ),
    )

    set_id: Field[str] = field(
        definition=_text(
            "The figure's identifier as the file writes it.",
            "The line states no identifier.",
        ),
        meaning=Omitted,
    )
    description: Field[str] = field(
        definition=_text(
            "The pathway's description as the file writes it.",
            "The line states no description.",
        ),
        meaning=Omitted,
    )
    members: Field[str] = field(
        definition=_text(
            "The figure's chemical list, one tab-separated identifier per chemical.",
            "The line lists no chemical.",
        ),
        meaning=Omitted,
    )
