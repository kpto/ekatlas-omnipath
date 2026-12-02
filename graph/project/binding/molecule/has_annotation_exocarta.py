"""Bind the cargo rows to the HAS_ANNOTATION edge."""

from ekatlas import (
    FLOAT, BindingOptions, Claim, EdgeValues, Limitation, Meaning, NullableType,
    Purpose, edge_binding, value_expression,
)

from project.graph.molecule.has_annotation__annotation import HasAnnotationEdge
from project.relation.source.exocarta.cargo import ExoCartaCargo


cargo = ExoCartaCargo.row_source()


exocarta_has_annotation_binding = edge_binding(
    target=HasAnnotationEdge,
    rows=cargo,
    bind=lambda row: EdgeValues(
        build_key=value_expression("HGNC:")
        .append(row.gene_symbol.alter_rows().drop_null())
        .append("::HAS_ANNOTATION::EXOCARTA:")
        .append(row.gene_symbol.alter_rows().drop_null())
        .append("::")
        .append(row.content_type.alter_rows().drop_null()),
        source_build_key=value_expression("HGNC:").append(
            row.gene_symbol.alter_rows().drop_null()
        ),
        target_build_key=value_expression("EXOCARTA:")
        .append(row.gene_symbol.alter_rows().drop_null())
        .append("::")
        .append(row.content_type.alter_rows().drop_null()),
        properties=HasAnnotationEdge(
            score=value_expression(None, logical_type=NullableType(FLOAT))
        ),
    ),
    name="exocarta_has_annotation",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The cargo relation fulfils the HAS_ANNOTATION use as the link from a gene to what the resource reports as its vesicle cargo: each row supplies one edge, keyed by the gene and the annotation.",
                limitations=(Limitation("The edge carries no score."),),
            ),
            claims=(Claim("One cargo row produces one HAS_ANNOTATION edge."),),
        ),
    ),
)
