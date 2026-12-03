"""Bind the atlas's endocrine genes to the annotation record."""

from ekatlas import (
    STR,
    BindingOptions,
    Claim,
    Limitation,
    Meaning,
    NodeValues,
    NullableType,
    Purpose,
    node_binding,
    value_expression,
)

from project.graph.annotation.node import AnnotationNode
from project.relation.derived.hormone2cell_annotations.relation import (
    Hormone2cellAnnotations,
)


rows = Hormone2cellAnnotations.row_source()


hormone2cell_annotation_binding = node_binding(
    target=AnnotationNode,
    rows=rows,
    bind=lambda row: NodeValues(
        build_key=value_expression("HORMONE2CELL:")
        .append(row.gene)
        .append("::")
        .append(row.category),
        properties=AnnotationNode(
            label=value_expression("endocrine gene"),
            value=row.category,
            source=value_expression("Hormone2Cell"),
            term=value_expression(None, logical_type=NullableType(STR)),
        ),
    ),
    name="hormone2cell_annotation",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The hormone2cell_annotations relation fulfils the annotation use as one "
                "endocrine category an atlas places a gene in: each row supplies one "
                "annotation, keyed by the gene and the category, carrying the category.",
                limitations=(
                    Limitation(
                        "The category is the atlas's own word (a hormone or a receptor) "
                        "and is carried as the annotation's value."
                    ),
                ),
            ),
            claims=(Claim("One classified gene produces one annotation node."),),
        ),
    ),
)
