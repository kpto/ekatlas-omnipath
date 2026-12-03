"""Bind the resource's regulatory elements to the HAS_ANNOTATION edge."""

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
from project.relation.derived.oreganno_annotations.relation import (
    OregannoAnnotations,
)


rows = OregannoAnnotations.row_source()


oreganno_has_annotation_binding = edge_binding(
    target=HasAnnotationEdge,
    rows=rows,
    bind=lambda row: EdgeValues(
        build_key=value_expression("HGNC:")
        .append(row.gene)
        .append("::HAS_ANNOTATION::OREGANNO:")
        .append(row.gene)
        .append("::")
        .append(row.element_type)
        .append("::")
        .append(row.pmid),
        source_build_key=value_expression("HGNC:").append(row.gene),
        target_build_key=value_expression("OREGANNO:")
        .append(row.gene)
        .append("::")
        .append(row.element_type)
        .append("::")
        .append(row.pmid),
        properties=HasAnnotationEdge(
            score=value_expression(None, logical_type=NullableType(FLOAT))
        ),
    ),
    name="oreganno_has_annotation",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The oreganno_annotations relation fulfils the HAS_ANNOTATION use as the "
                "link from a gene to a regulatory element the resource records near it: "
                "each row supplies one edge, keyed by the gene and the annotation.",
                limitations=(Limitation("The edge carries no score."),),
            ),
            claims=(Claim("One element row produces one edge."),),
        ),
    ),
)
