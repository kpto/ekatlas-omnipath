"""The gene-set lines, as the file states them."""

from ekatlas import (
    Contract,
    Definition,
    Field,
    FieldDefinition,
    Limitation,
    Meaning,
    Omitted,
    Purpose,
    SourceRelation,
    SourceRelationOptions,
    field,
)

from project.asset.kegg_pws import KeggPws


def _text(value: str, absence: str) -> FieldDefinition:
    return FieldDefinition(value, null_meaning=absence)


class KeggGeneSets(SourceRelation[KeggPws]):
    options = SourceRelationOptions(
        name="kegg_gene_sets",
        contract=Contract(
            definition=Definition(
                grain="one row per pathway the file states",
                identity=("set_id",),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the pathways the file states, one row per pathway with its "
                    "identifier, description and protein list.",
                    limitations=(
                        Limitation(
                            "A row's protein list is one text value in the file's "
                            "order; the graph expands it in a relation, not here."
                        ),
                    ),
                ),
            ),
        ),
    )

    set_id: Field[str] = field(
        definition=_text(
            "The pathway's identifier as the file writes it.",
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
            "The pathway's protein list, one tab-separated accession per member.",
            "The line lists no protein.",
        ),
        meaning=Omitted,
    )
