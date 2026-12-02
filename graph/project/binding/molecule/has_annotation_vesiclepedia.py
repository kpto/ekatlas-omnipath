"""Bind the cargo rows to the HAS_ANNOTATION edge."""

from ekatlas import (
    FLOAT, BindingOptions, Claim, EdgeValues, Limitation, Meaning, NullableType,
    Purpose, edge_binding, value_expression,
)

from project.graph.molecule.has_annotation__annotation import HasAnnotationEdge
from project.relation.derived.vesiclepedia_cargo.relation import (
    VesiclepediaCargoClaims,
)


cargo = VesiclepediaCargoClaims.row_source()


vesiclepedia_has_annotation_binding = edge_binding(
    target=HasAnnotationEdge,
    rows=cargo,
    bind=lambda row: EdgeValues(
        build_key=value_expression("HGNC:")
        .append(row.gene_symbol)
        .append("::HAS_ANNOTATION::VESICLEPEDIA:")
        .append(row.gene_symbol)
        .append("::")
        .append(row.content_type),
        source_build_key=value_expression("HGNC:").append(
            row.gene_symbol
        ),
        target_build_key=value_expression("VESICLEPEDIA:")
        .append(row.gene_symbol)
        .append("::")
        .append(row.content_type),
        properties=HasAnnotationEdge(
            score=value_expression(None, logical_type=NullableType(FLOAT))
        ),
    ),
    name="vesiclepedia_has_annotation",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The vesiclepedia_cargo_claims relation fulfils the HAS_ANNOTATION use as the link from a gene to what the resource reports as its vesicle cargo: each row supplies one edge, keyed by the gene and the annotation.",
                limitations=(Limitation("The edge carries no score."),),
            ),
            claims=(Claim("One cargo row produces one HAS_ANNOTATION edge."),),
        ),
    ),
)
