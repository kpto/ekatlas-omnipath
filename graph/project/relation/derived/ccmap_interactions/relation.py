"""The cell map's binding edges, keyed by the two proteins' symbols."""

from ekatlas import (
    Claim,
    Contract,
    Definition,
    DerivedRelation,
    DerivedRelationOptions,
    FieldDefinition,
    Limitation,
    Meaning,
    Omitted,
    Purpose,
    Selection,
    Shape,
    computed_field,
    value_expression,
)

from project.expression.upper import upper
from project.relation.source.ccmap_edges.edge_rows import CcmapEdgeRows


rows = CcmapEdgeRows.row_source()


class CcmapKey(Shape):
    left_symbol: Selection[str]
    right_symbol: Selection[str]
    reference: Selection[str]


# The map spells its symbols inconsistently; the graph keys molecules by the
# upper-case symbol, so the symbol is raised and the publication kept.
pairs = rows.group_by(
    keys=CcmapKey,
    by=lambda row: {
        "left_symbol": value_expression("HGNC:").append(
            upper(row.gene_symbol_a.alter_rows().drop_null())
        ),
        "right_symbol": value_expression("HGNC:").append(
            upper(row.gene_symbol_b.alter_rows().drop_null())
        ),
        "reference": row.interaction_pubmed_id.default_to(""),
    },
)

pair_key = pairs.shape.by


class CcmapInteractions(DerivedRelation(pairs)):
    options = DerivedRelationOptions(
        name="ccmap_interactions",
        contract=Contract(
            definition=Definition(
                grain="one row per pair and publication the map states",
                identity=("left_symbol", "right_symbol", "reference"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the binding edges the map records, keyed by the two "
                    "proteins' symbols, so a consumer can follow what the map records "
                    "as bound.",
                    limitations=(
                        Limitation(
                            "The map spells symbols inconsistently; the graph raises "
                            "each symbol to the upper-case form it keys molecules by."
                        ),
                        Limitation(
                            "The map records the pair with no direction, method or "
                            "type beyond its binding kind."
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "One row is one pair the map records as bound, with the "
                        "publication it cites."
                    ),
                ),
            ),
        ),
    )

    left_symbol = computed_field(
        pair_key.extract(lambda key: key.left_symbol),
        definition=FieldDefinition("The first protein's symbol with its system."),
        meaning=Omitted,
    )
    right_symbol = computed_field(
        pair_key.extract(lambda key: key.right_symbol),
        definition=FieldDefinition("The second protein's symbol with its system."),
        meaning=Omitted,
    )
    reference = computed_field(
        pair_key.extract(lambda key: key.reference),
        definition=FieldDefinition(
            "The publication the map cites, or the empty string where it cites none.",
        ),
        meaning=Omitted,
    )
    asserted_by = computed_field(
        value_expression("CellMap"),
        definition=FieldDefinition("The map that states the pair."),
        meaning=Omitted,
    )
