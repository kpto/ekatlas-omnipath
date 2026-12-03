"""The gene-set lines, as the file states them."""

from ekatlas import (
    Contract, Definition, Field, FieldDefinition, Limitation, Meaning, Omitted,
    Purpose, SourceRelation, SourceRelationOptions, field,
)

from project.asset.pfocr import Pfocr


def _text(value: str, absence: str) -> FieldDefinition:
    return FieldDefinition(value, null_meaning=absence)


class PfocrGeneSets(SourceRelation[Pfocr]):
    options = SourceRelationOptions(
        name="pfocr_gene_sets",
        contract=Contract(
            definition=Definition(
                grain="one row per figure the file states",
                identity=("set_id",),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the gene sets the file states, one row per figure with its "
                    "identifier, description and gene list.",
                    limitations=(
                        Limitation(
                            "A row's gene list is one text value in the file's order; "
                            "the graph expands it in a relation, not here."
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
            "The figure's gene list, one tab-separated identifier per gene.",
            "The line lists no gene.",
        ),
        meaning=Omitted,
    )
