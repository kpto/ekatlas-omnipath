"""Bind the disease-map interaction rows to the INTERACTS_WITH edge."""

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
from project.relation.source.alzpathway.pairs import AlzpathwayRows


rows = AlzpathwayRows.row_source()


alzpathway_interacts_with_binding = edge_binding(
    target=InteractsWithEdge,
    rows=rows,
    bind=lambda row: EdgeValues(
        build_key=value_expression("UNIPROT:")
        .append(row.source_accession.alter_rows().drop_null())
        .append("::INTERACTS_WITH::UNIPROT:")
        .append(row.target_accession.alter_rows().drop_null())
        .append("::")
        .append(row.references.default_to(""))
        .append("::ALZPATHWAY"),
        source_build_key=value_expression("UNIPROT:").append(
            row.source_accession.alter_rows().drop_null()
        ),
        target_build_key=value_expression("UNIPROT:").append(
            row.target_accession.alter_rows().drop_null()
        ),
        properties=InteractsWithEdge(
            detection_method=value_expression(None, logical_type=NullableType(STR)),
            detection_method_term=value_expression("unstated"),
            interaction_kind=row.interaction_kind,
            interaction_type_term=value_expression("unstated"),
            asserted_by=value_expression("AlzPathway"),
            reference=row.references,
        ),
    ),
    name="alzpathway_interacts_with",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The alzpathway_rows relation fulfils the INTERACTS_WITH use as the link "
                "between two proteins a curated disease map records as interacting: each "
                "row supplies one edge, keyed by the two accessions and the source, "
                "covering every pair the map records and carrying the map's kind and "
                "reference.",
                limitations=(
                    Limitation(
                        "The edge states the map's own kind and not a detection method; "
                        "the map records no direction.",
                    ),
                ),
            ),
            claims=(Claim("One map row produces one edge."),),
        ),
    ),
)
