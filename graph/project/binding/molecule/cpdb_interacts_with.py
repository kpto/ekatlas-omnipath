"""Bind the aggregation resource's pairs to the INTERACTS_WITH edge."""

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
from project.relation.derived.cpdb_interactions.relation import CpdbInteractions


interactions = CpdbInteractions.row_source()


cpdb_interacts_with_binding = edge_binding(
    target=InteractsWithEdge,
    rows=interactions,
    bind=lambda row: EdgeValues(
        build_key=row.symbol_a.append("::INTERACTS_WITH::")
        .append(row.symbol_b)
        .append("::")
        .append(row.reference)
        .append("::ConsensusPathDB"),
        source_build_key=row.symbol_a,
        target_build_key=row.symbol_b,
        properties=InteractsWithEdge(
            detection_method=value_expression(None, logical_type=NullableType(STR)),
            detection_method_term=value_expression("unstated"),
            interaction_kind=value_expression("protein interaction"),
            interaction_type_term=value_expression("unstated"),
            asserted_by=value_expression("ConsensusPathDB"),
            reference=row.reference,
        ),
    ),
    name="cpdb_interacts_with",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The cpdb_interactions relation fulfils the INTERACTS_WITH use as the "
                "link between two molecules the resource lists as a protein "
                "interaction: each row supplies one edge, keyed by the two gene names, "
                "the reference and the source, covering every binary interaction the "
                "resource lists and carrying the reference it states.",
                limitations=(
                    Limitation(
                        "The edge carries no detection method and no interaction type, "
                        "because the aggregated line states neither; the reference is "
                        "the first of the line's publications, not the whole list."
                    ),
                ),
            ),
            claims=(Claim("One binary interaction row produces one edge."),),
        ),
    ),
)
