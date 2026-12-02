"""Bind the domain-motif interactions to the INTERACTS_WITH edge."""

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
from project.relation.derived.lmpid_interactions.relation import LmpidInteractions


interactions = LmpidInteractions.row_source()


lmpid_interacts_with_binding = edge_binding(
    target=InteractsWithEdge,
    rows=interactions,
    bind=lambda row: EdgeValues(
        build_key=row.left_key.append("::INTERACTS_WITH::")
        .append(row.right_key)
        .append("::")
        .append(row.motif)
        .append("::")
        .append(row.position)
        .append("::LMPID"),
        source_build_key=row.left_key,
        target_build_key=row.right_key,
        properties=InteractsWithEdge(
            detection_method=value_expression(None, logical_type=NullableType(STR)),
            detection_method_term=value_expression("unstated"),
            interaction_kind=value_expression("domain-motif"),
            interaction_type_term=value_expression("unstated"),
            asserted_by=value_expression("LMPID"),
            reference=value_expression(None, logical_type=NullableType(STR)),
        ),
    ),
    name="lmpid_interacts_with",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The lmpid_interactions relation fulfils the INTERACTS_WITH use as the "
                "link between two proteins the resource records as interacting through a "
                "domain and a motif: each row supplies one edge, keyed by the two "
                "accessions, the motif, its position and the source, covering every "
                "record and carrying the kind of interaction.",
                limitations=(
                    Limitation(
                        "The edge carries no reference and no detection method; the motif "
                        "and its position are in the key and not on the edge."
                    ),
                ),
            ),
            claims=(Claim("One domain-motif record produces one edge."),),
        ),
    ),
)
