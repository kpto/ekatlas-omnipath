"""Bind the pathway export's pairs to the INTERACTS_WITH edge."""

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
from project.relation.derived.netpath_interactions.relation import (
    NetPathInteractions,
)


interactions = NetPathInteractions.row_source()


netpath_interacts_with_binding = edge_binding(
    target=InteractsWithEdge,
    rows=interactions,
    bind=lambda row: EdgeValues(
        build_key=row.symbol_a.append("::INTERACTS_WITH::")
        .append(row.symbol_b)
        .append("::")
        .append(row.pmid)
        .append("::NetPath"),
        source_build_key=row.symbol_a,
        target_build_key=row.symbol_b,
        properties=InteractsWithEdge(
            detection_method=value_expression(None, logical_type=NullableType(STR)),
            detection_method_term=value_expression("unstated"),
            interaction_kind=row.interaction_type,
            interaction_type_term=row.interaction_type_id,
            asserted_by=value_expression("NetPath"),
            reference=row.pmid,
        ),
    ),
    name="netpath_interacts_with",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The netpath_interactions relation fulfils the INTERACTS_WITH use as "
                "the link between two molecules the resource records as physically "
                "interacting and names the vocabulary term of the interaction type: "
                "each row supplies one edge, keyed by the two symbols, the reference "
                "and the source, covering every binary interaction whose interactors "
                "the graph's scope reads and carrying the type, the term and the "
                "reference.",
                limitations=(
                    Limitation(
                        "A row whose symbol is absent supplies no edge; the edge "
                        "carries no detection method, because the export states it per "
                        "experiment and this relation does not read the experiment list."
                    ),
                ),
            ),
            claims=(Claim("One binary interaction row produces one edge."),),
        ),
    ),
)
