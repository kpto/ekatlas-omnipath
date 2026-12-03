"""Bind the curated interaction rows to the INTERACTS_WITH edge."""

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
from project.relation.source.arn.pairs import ArnRows


rows = ArnRows.row_source()


arn_interacts_with_binding = edge_binding(
    target=InteractsWithEdge,
    rows=rows,
    bind=lambda row: EdgeValues(
        build_key=value_expression("UNIPROT:")
        .append(row.protein_a.alter_rows().drop_null())
        .append("::INTERACTS_WITH::UNIPROT:")
        .append(row.protein_b.alter_rows().drop_null())
        .append("::")
        .append(row.reference.default_to(""))
        .append("::ARN"),
        source_build_key=value_expression("UNIPROT:").append(
            row.protein_a.alter_rows().drop_null()
        ),
        target_build_key=value_expression("UNIPROT:").append(
            row.protein_b.alter_rows().drop_null()
        ),
        properties=InteractsWithEdge(
            detection_method=value_expression(None, logical_type=NullableType(STR)),
            detection_method_term=value_expression("unstated"),
            interaction_kind=value_expression(None, logical_type=NullableType(STR)),
            interaction_type_term=value_expression("unstated"),
            asserted_by=value_expression("ARN"),
            reference=row.reference,
        ),
    ),
    name="arn_interacts_with",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The arn_rows relation fulfils the INTERACTS_WITH use as the link between "
                "two proteins a curated resource records as related: each row supplies "
                "one edge, keyed by the two accessions and the source, covering every "
                "pair the resource records and carrying the reference.",
                limitations=(
                    Limitation(
                        "The edge carries no kind and no method, because the file states "
                        "its evidence as unlabelled numeric features by position."
                    ),
                ),
            ),
            claims=(Claim("One resource row produces one edge."),),
        ),
    ),
)
