"""The gene-set lines, as the file states them."""

from ekatlas import (
    Contract, Definition, Field, FieldDefinition, Limitation, Meaning, Omitted,
    Purpose, SourceRelation, SourceRelationOptions, field,
)

from project.asset.msigdb_wikipathways import MsigdbWikipathways


def _text(value: str, absence: str) -> FieldDefinition:
    return FieldDefinition(value, null_meaning=absence)


class MsigdbWikipathwaysGeneSets(SourceRelation[MsigdbWikipathways]):
    options = SourceRelationOptions(
        name="msigdb_wikipathways_sets",
        contract=Contract(
            definition=Definition(
                grain="one row per gene set the file states",
                identity=("set_id",),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the gene sets the file states, one row per set with its "
                    "identifier, its description and its gene list.",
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
            "The set's identifier as the file writes it.",
            "The line states no identifier.",
        ),
        meaning=Omitted,
    )
    description: Field[str] = field(
        definition=_text(
            "The set's second column, its web-page address.",
            "The line states no second column.",
        ),
        meaning=Omitted,
    )
    members: Field[str] = field(
        definition=_text(
            "The set's gene list, one tab-separated symbol per gene.",
            "The line lists no gene.",
        ),
        meaning=Omitted,
    )
