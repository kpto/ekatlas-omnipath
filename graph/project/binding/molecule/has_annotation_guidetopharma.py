"""Bind the guide's ligand-target pairs to the HAS_ANNOTATION edge."""

from ekatlas import (
    FLOAT,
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

from project.graph.molecule.has_annotation__annotation import HasAnnotationEdge
from project.relation.derived.guidetopharma_annotations.relation import (
    GuidetopharmaAnnotations,
)


rows = GuidetopharmaAnnotations.row_source()


guidetopharma_has_annotation_binding = edge_binding(
    target=HasAnnotationEdge,
    rows=rows,
    bind=lambda row: EdgeValues(
        build_key=value_expression("HGNC:")
        .append(row.target_gene)
        .append("::HAS_ANNOTATION::GTP:")
        .append(row.target_gene)
        .append("::")
        .append(row.ligand)
        .append("::")
        .append(row.action),
        source_build_key=value_expression("HGNC:").append(row.target_gene),
        target_build_key=value_expression("GTP:")
        .append(row.target_gene)
        .append("::")
        .append(row.ligand)
        .append("::")
        .append(row.action),
        properties=HasAnnotationEdge(
            score=value_expression(None, logical_type=NullableType(FLOAT))
        ),
    ),
    name="guidetopharma_has_annotation",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The guidetopharma_annotations relation fulfils the HAS_ANNOTATION use "
                "as the link from a target gene to a ligand the guide associates with "
                "it: each row supplies one edge, keyed by the gene and the annotation.",
                limitations=(Limitation("The edge carries no score."),),
            ),
            claims=(Claim("One ligand-target pair produces one edge."),),
        ),
    ),
)
