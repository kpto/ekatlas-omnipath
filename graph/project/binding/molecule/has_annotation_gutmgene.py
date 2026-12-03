"""Bind the recorded microbe-to-gene effects to the HAS_ANNOTATION edge."""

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
from project.relation.derived.gutmgene_annotations.relation import (
    GutmgeneAnnotations,
)


rows = GutmgeneAnnotations.row_source()


gutmgene_has_annotation_binding = edge_binding(
    target=HasAnnotationEdge,
    rows=rows,
    bind=lambda row: EdgeValues(
        build_key=value_expression("ENTREZ:")
        .append(row.gene_id)
        .append("::HAS_ANNOTATION::GUTMGENE:")
        .append(row.gene_id)
        .append("::")
        .append(row.gut_microbiota)
        .append("::")
        .append(row.alteration)
        .append("::")
        .append(row.pmid),
        source_build_key=value_expression("ENTREZ:").append(row.gene_id),
        target_build_key=value_expression("GUTMGENE:")
        .append(row.gene_id)
        .append("::")
        .append(row.gut_microbiota)
        .append("::")
        .append(row.alteration)
        .append("::")
        .append(row.pmid),
        properties=HasAnnotationEdge(
            score=value_expression(None, logical_type=NullableType(FLOAT))
        ),
    ),
    name="gutmgene_has_annotation",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The gutmgene_annotations relation fulfils the HAS_ANNOTATION use as "
                "the link from a host gene to a recorded effect of a microbe on it: "
                "each row supplies one edge, keyed by the gene and the annotation.",
                limitations=(Limitation("The edge carries no score."),),
            ),
            claims=(Claim("One recorded effect produces one edge."),),
        ),
    ),
)
