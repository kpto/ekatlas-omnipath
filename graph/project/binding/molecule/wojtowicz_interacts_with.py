"""Bind the screen's binding pairs to the INTERACTS_WITH edge."""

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
from project.relation.derived.wojtowicz_interactions.relation import (
    WojtowiczInteractions,
)


interactions = WojtowiczInteractions.row_source()


wojtowicz_interacts_with_binding = edge_binding(
    target=InteractsWithEdge,
    rows=interactions,
    bind=lambda row: EdgeValues(
        build_key=row.left_symbol.append("::INTERACTS_WITH::")
        .append(row.right_symbol)
        .append("::Wojtowicz2020"),
        source_build_key=row.left_symbol,
        target_build_key=row.right_symbol,
        properties=InteractsWithEdge(
            detection_method=value_expression(None, logical_type=NullableType(STR)),
            detection_method_term=value_expression("unstated"),
            interaction_kind=value_expression("protein interaction"),
            interaction_type_term=value_expression("unstated"),
            asserted_by=value_expression("Wojtowicz 2020"),
            reference=value_expression(None, logical_type=NullableType(STR)),
        ),
    ),
    name="wojtowicz_interacts_with",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The wojtowicz_interactions relation fulfils the INTERACTS_WITH use as "
                "the link between two molecules a screen found to bind: each row "
                "supplies one edge, keyed by the two gene names and the screen, "
                "covering every pair the screen calls bound.",
                limitations=(
                    Limitation(
                        "The edge carries no detection method and no reference; the "
                        "screen states a binding call and its measurements, which the "
                        "graph leaves."
                    ),
                ),
            ),
            claims=(Claim("One binding pair produces one edge."),),
        ),
    ),
)
