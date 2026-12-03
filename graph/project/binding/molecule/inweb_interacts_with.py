"""Bind the integrated interactome's pairs to the INTERACTS_WITH edge."""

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
from project.relation.derived.inweb_pairs.relation import InwebPairs


pairs = InwebPairs.row_source()


inweb_interacts_with_binding = edge_binding(
    target=InteractsWithEdge,
    rows=pairs,
    bind=lambda row: EdgeValues(
        build_key=row.left_symbol.append("::INTERACTS_WITH::")
        .append(row.right_symbol)
        .append("::")
        .append(row.asserted_by)
        .append("::INWEB"),
        source_build_key=row.left_symbol,
        target_build_key=row.right_symbol,
        properties=InteractsWithEdge(
            detection_method=value_expression(None, logical_type=NullableType(STR)),
            detection_method_term=value_expression("unstated"),
            interaction_kind=value_expression(None, logical_type=NullableType(STR)),
            interaction_type_term=value_expression("unstated"),
            asserted_by=row.asserted_by,
            reference=value_expression(None, logical_type=NullableType(STR)),
        ),
    ),
    name="inweb_interacts_with",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The inweb_pairs relation fulfils the INTERACTS_WITH use as the link "
                "between two genes the integrated resource records as interacting: "
                "each row supplies one edge, keyed by the two symbols and the "
                "contributing set, covering every pair and set the resource states and "
                "naming the set that asserts it.",
                limitations=(
                    Limitation(
                        "The edge carries no method and no reference; the resource states "
                        "only its integrated claim and the set for the pair."
                    ),
                ),
            ),
            claims=(Claim("One pair row produces one edge."),),
        ),
    ),
)
