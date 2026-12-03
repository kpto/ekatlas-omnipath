"""Bind the cell map's binding edges to the INTERACTS_WITH edge."""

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
from project.relation.derived.ccmap_interactions.relation import CcmapInteractions


interactions = CcmapInteractions.row_source()


ccmap_interacts_with_binding = edge_binding(
    target=InteractsWithEdge,
    rows=interactions,
    bind=lambda row: EdgeValues(
        build_key=row.left_symbol.append("::INTERACTS_WITH::")
        .append(row.right_symbol)
        .append("::")
        .append(row.reference)
        .append("::CellMap"),
        source_build_key=row.left_symbol,
        target_build_key=row.right_symbol,
        properties=InteractsWithEdge(
            detection_method=value_expression(None, logical_type=NullableType(STR)),
            detection_method_term=value_expression("unstated"),
            interaction_kind=value_expression("protein interaction"),
            interaction_type_term=value_expression("unstated"),
            asserted_by=value_expression("CellMap"),
            reference=row.reference,
        ),
    ),
    name="ccmap_interacts_with",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The ccmap_interactions relation fulfils the INTERACTS_WITH use as the "
                "link between two molecules the map records as bound: each row supplies "
                "one edge, keyed by the two symbols, the publication and the map, "
                "covering every binding edge the map states and carrying its citation.",
                limitations=(
                    Limitation(
                        "The edge carries no detection method and no interaction type, "
                        "because the map's edges state neither."
                    ),
                ),
            ),
            claims=(Claim("One binding edge row produces one edge."),),
        ),
    ),
)
