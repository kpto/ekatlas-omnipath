"""Bind the adhesion binding pairs to the INTERACTS_WITH edge."""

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
from project.relation.derived.adhesome_pairs.relation import AdhesomePairs


pairs = AdhesomePairs.row_source()


adhesome_interacts_with_binding = edge_binding(
    target=InteractsWithEdge,
    rows=pairs,
    bind=lambda row: EdgeValues(
        build_key=row.left_key.append("::INTERACTS_WITH::")
        .append(row.right_key)
        .append("::")
        .append(row.attributed_to)
        .append("::")
        .append(row.pmid),
        source_build_key=row.left_key,
        target_build_key=row.right_key,
        properties=InteractsWithEdge(
            detection_method=value_expression(None, logical_type=NullableType(STR)),
            interaction_kind=value_expression("physical"),
            detection_method_term=value_expression("unstated"),
            interaction_type_term=value_expression("unstated"),
            asserted_by=row.attributed_to,
            reference=row.pmid,
        ),
    ),
    name="adhesome_interacts_with",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The adhesome_pairs relation fulfils the INTERACTS_WITH use as the "
                "link between two proteins the resource records as binding: each row "
                "supplies one edge, keyed by the pair, the attributed database and the "
                "publication, covering every binding row the resource states and "
                "carrying the kind, the attributed database and the reference.",
                limitations=(
                    Limitation(
                        "The resource states no experimental system, so the detection "
                        "method is absent and its vocabulary term is 'unstated'; the "
                        "edge carries no effect, because a binding is unsigned."
                    ),
                ),
            ),
            claims=(Claim("One binding row produces one INTERACTS_WITH edge."),),
        ),
    ),
)
