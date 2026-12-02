"""Bind the interaction map's pairs to the INTERACTS_WITH edge."""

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
from project.relation.derived.acsn_interactions.relation import AcsnInteractions


interactions = AcsnInteractions.row_source()


acsn_interacts_with_binding = edge_binding(
    target=InteractsWithEdge,
    rows=interactions,
    bind=lambda row: EdgeValues(
        build_key=row.left_symbol.append("::INTERACTS_WITH::")
        .append(row.right_symbol)
        .append("::")
        .append(row.interaction_kind)
        .append("::ACSN"),
        source_build_key=row.left_symbol,
        target_build_key=row.right_symbol,
        properties=InteractsWithEdge(
            detection_method=value_expression(None, logical_type=NullableType(STR)),
            detection_method_term=value_expression("unstated"),
            interaction_kind=row.interaction_kind,
            interaction_type_term=value_expression("unstated"),
            asserted_by=value_expression("ACSN"),
            reference=value_expression(None, logical_type=NullableType(STR)),
        ),
    ),
    name="acsn_interacts_with",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The acsn_interactions relation fulfils the INTERACTS_WITH use as the "
                "link between two molecules a curated map relates: each row supplies one "
                "edge, keyed by the two symbols, the interaction kind and the source, "
                "covering every member pair the map's entity relation yields and carrying "
                "the type.",
                limitations=(
                    Limitation(
                        "The edge carries no reference and no detection method; the map "
                        "states its types in its own vocabulary and the graph carries "
                        "them as stated."
                    ),
                ),
            ),
            claims=(Claim("One member pair produces one edge."),),
        ),
    ),
)
