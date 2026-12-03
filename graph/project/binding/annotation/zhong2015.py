"""Bind the classified genes to the annotation record."""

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
from project.relation.derived.zhong2015_annotations.relation import (
    Zhong2015Annotations,
)


rows = Zhong2015Annotations.row_source()


zhong2015_annotation_binding = node_binding(
    target=AnnotationNode,
    rows=rows,
    bind=lambda row: NodeValues(
        build_key=value_expression("ZHONG2015:")
        .append(row.symbol)
        .append("::")
        .append(row.cam_type),
        properties=AnnotationNode(
            label=value_expression("cancer-associated molecule"),
            value=row.cam_type,
            source=value_expression("Zhong 2015"),
            term=value_expression(None, logical_type=NullableType(STR)),
        ),
    ),
    name="zhong2015_annotation",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The zhong2015_annotations relation fulfils the annotation use as one "
                "gene a census places among cancer-associated molecules: each row "
                "supplies one annotation, keyed by the gene and the class, carrying the "
                "class the census states.",
                limitations=(
                    Limitation(
                        "The class is the census's own short code and is carried as the "
                        "annotation's value, not resolved onto a vocabulary."
                    ),
                ),
            ),
            claims=(Claim("One classified-gene row produces one annotation node."),),
        ),
    ),
)
