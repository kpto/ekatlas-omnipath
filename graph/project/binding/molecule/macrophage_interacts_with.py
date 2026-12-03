"""Bind the cell-map binding pairs to the INTERACTS_WITH edge."""

from ekatlas import (
    STR,
    BindingOptions,
    Claim,
    EdgeValues,
    Limitation,
    Meaning,
    NullableType,
    Purpose,
    edge_binding,
    value_expression,
)

from project.graph.molecule.interacts_with__molecule import InteractsWithEdge
from project.relation.derived.macrophage_pairs.relation import MacrophagePairs


pairs = MacrophagePairs.row_source()


macrophage_interacts_with_binding = edge_binding(
    target=InteractsWithEdge,
    rows=pairs,
    bind=lambda row: EdgeValues(
        build_key=row.left_symbol.append("::INTERACTS_WITH::")
        .append(row.right_symbol)
        .append("::")
        .append(row.reference)
        .append("::MACROPHAGE"),
        source_build_key=row.left_symbol,
        target_build_key=row.right_symbol,
        properties=InteractsWithEdge(
            detection_method=value_expression(None, logical_type=NullableType(STR)),
            detection_method_term=value_expression("unstated"),
            interaction_kind=row.interaction_kind,
            interaction_type_term=value_expression("unstated"),
            asserted_by=value_expression("Macrophage"),
            reference=row.reference,
        ),
    ),
    name="macrophage_interacts_with",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The macrophage_pairs relation fulfils the INTERACTS_WITH use as the "
                "link between two genes the map records as binding: each row supplies "
                "one edge, keyed by the two symbols, the reference and the source, "
                "covering every binding pair the map records.",
                limitations=(
                    Limitation(
                        "The edge carries no method and no direction; the map records a "
                        "location that is not carried."
                    ),
                ),
            ),
            claims=(Claim("One binding pair produces one edge."),),
        ),
    ),
)
