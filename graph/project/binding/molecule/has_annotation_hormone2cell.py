"""Bind the atlas's endocrine genes to the HAS_ANNOTATION edge."""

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
from project.relation.derived.hormone2cell_annotations.relation import (
    Hormone2cellAnnotations,
)


rows = Hormone2cellAnnotations.row_source()


hormone2cell_has_annotation_binding = edge_binding(
    target=HasAnnotationEdge,
    rows=rows,
    bind=lambda row: EdgeValues(
        build_key=value_expression("HGNC:")
        .append(row.gene)
        .append("::HAS_ANNOTATION::HORMONE2CELL:")
        .append(row.gene)
        .append("::")
        .append(row.category),
        source_build_key=value_expression("HGNC:").append(row.gene),
        target_build_key=value_expression("HORMONE2CELL:")
        .append(row.gene)
        .append("::")
        .append(row.category),
        properties=HasAnnotationEdge(
            score=value_expression(None, logical_type=NullableType(FLOAT))
        ),
    ),
    name="hormone2cell_has_annotation",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The hormone2cell_annotations relation fulfils the HAS_ANNOTATION use as "
                "the link from a gene to an endocrine category an atlas places it in: "
                "each row supplies one edge, keyed by the gene and the annotation.",
                limitations=(Limitation("The edge carries no score."),),
            ),
            claims=(Claim("One classified gene produces one edge."),),
        ),
    ),
)
