"""Bind the mammalian interaction rows to the INTERACTS_WITH edge."""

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
from project.relation.derived.mppi_interactions.relation import MppiInteractions


interactions = MppiInteractions.row_source()


mppi_interacts_with_binding = edge_binding(
    target=InteractsWithEdge,
    rows=interactions,
    bind=lambda row: EdgeValues(
        build_key=row.symbol_a.append("::INTERACTS_WITH::")
        .append(row.symbol_b)
        .append("::")
        .append(row.pmid)
        .append("::")
        .append(row.detection_method_term)
        .append("::MIPS"),
        source_build_key=row.symbol_a,
        target_build_key=row.symbol_b,
        properties=InteractsWithEdge(
            detection_method=row.detection_method,
            detection_method_term=row.detection_method_term,
            interaction_kind=value_expression(None, logical_type=NullableType(STR)),
            interaction_type_term=value_expression("unstated"),
            asserted_by=value_expression("MIPS"),
            reference=row.pmid,
        ),
    ),
    name="mppi_interacts_with",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The mppi_interactions relation fulfils the INTERACTS_WITH use as the "
                "link between two molecules the database records as physically "
                "interacting and names the vocabulary term of the detection method: "
                "each row supplies one edge, keyed by the two accessions, the "
                "reference, the method and the source, covering every interaction whose "
                "participants carry a UniProt accession and carrying the method and its "
                "term.",
                limitations=(
                    Limitation(
                        "The edge states no interaction type, because the level 1 export "
                        "states a detection method and no type."
                    ),
                ),
            ),
            claims=(Claim("One interaction row produces one edge."),),
        ),
    ),
)
