"""Bind the binary interaction rows to the INTERACTS_WITH edge."""

from ekatlas import (
    BindingOptions,
    Claim,
    EdgeValues,
    Limitation,
    Meaning,
    Purpose,
    edge_binding,
    value_expression,
)

from project.graph.molecule.interacts_with__molecule import InteractsWithEdge
from project.relation.derived.binary_interactions.relation import (
    BinaryInteractions,
)
from project.relation.derived.exchange_interactions.relation import (
    ExchangeInteractions,
)


interactions = BinaryInteractions.row_source()


interacts_with_binding = edge_binding(
    target=InteractsWithEdge,
    rows=interactions,
    bind=lambda row: EdgeValues(
        build_key=row.biogrid_interaction_id.alter_rows()
        .drop_null()
        .append("::INTERACTS_WITH::")
        .append(row.experimental_system.alter_rows().drop_null())
        .append("::")
        .append(row.pubmed_id.alter_rows().drop_null()),
        source_build_key=value_expression("HGNC:").append(
            row.official_symbol_interactor_a.alter_rows().drop_null()
        ),
        target_build_key=value_expression("HGNC:").append(
            row.official_symbol_interactor_b.alter_rows().drop_null()
        ),
        properties=InteractsWithEdge(
            detection_method=row.experimental_system,
            interaction_kind=row.experimental_system_type,
            detection_method_term=value_expression("unstated"),
            interaction_type_term=value_expression("unstated"),
            asserted_by=row.source_database,
            reference=row.pubmed_id,
        ),
    ),
    name="biogrid_interacts_with",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The binary_interactions relation fulfils the INTERACTS_WITH use as "
                "the link between two molecules the source records as physically "
                "interacting: each row supplies one edge, keyed by the source's "
                "interaction identifier, the experimental system and the publication, "
                "covering every record in the organisms the scope names and carrying "
                "the system, the kind of experiment, the throughput and the reference.",
                limitations=(
                    Limitation(
                        "A row whose interactor identifier is absent supplies no edge; "
                        "the same pair appears once per experiment and publication that "
                        "supports it."
                    ),
                ),
            ),
            claims=(Claim("One binary interaction row produces one edge."),),
        ),
    ),
)


exchange_interactions = ExchangeInteractions.row_source()


exchange_interacts_with_binding = edge_binding(
    target=InteractsWithEdge,
    rows=exchange_interactions,
    bind=lambda row: EdgeValues(
        build_key=row.unique_identifier_a.alter_rows()
        .drop_null()
        .append("::INTERACTS_WITH::")
        .append(row.unique_identifier_b.alter_rows().drop_null())
        .append("::")
        .append(row.pmid.alter_rows().drop_null())
        .append("::")
        .append(row.interaction_detection_method.default_to(""))
        .append("::")
        .append(row.interaction_type.default_to("")),
        source_build_key=row.unique_identifier_a.alter_rows().drop_null(),
        target_build_key=row.unique_identifier_b.alter_rows().drop_null(),
        properties=InteractsWithEdge(
            detection_method=row.interaction_detection_method,
            interaction_kind=row.interaction_type,
            detection_method_term=row.detection_method_id,
            interaction_type_term=row.interaction_type_id,
            asserted_by=row.source_database,
            reference=row.pmid,
        ),
    ),
    name="innatedb_interacts_with",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The exchange_interactions relation fulfils the INTERACTS_WITH use as "
                "the link between two molecules the resource records as physically "
                "interacting, and names the vocabulary term of the detection method: "
                "each row supplies one edge, keyed by the resource's two participant "
                "identifiers, the publication, the detection method and the "
                "interaction type, covering every "
                "record it states and "
                "carrying the detection method, the interaction type, the throughput "
                "the format does not state, and the reference.",
                limitations=(
                    Limitation(
                        "A row whose participant identifier is absent supplies no edge; "
                        "the pair is keyed in the resource's own identifier system, "
                        "because the format's alternative identifiers are lists this "
                        "relation does not read."
                    ),
                ),
            ),
            claims=(
                Claim("One interaction record produces one INTERACTS_WITH edge."),
            ),
        ),
    ),
)
