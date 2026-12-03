"""Bind the resource's RNA associations to the annotation record."""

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
from project.relation.derived.lncdisease_annotations.relation import (
    LncdiseaseAnnotations,
)


rows = LncdiseaseAnnotations.row_source()


lncdisease_annotation_binding = node_binding(
    target=AnnotationNode,
    rows=rows,
    bind=lambda row: NodeValues(
        build_key=value_expression("LNCDISEASE:")
        .append(row.gene)
        .append("::")
        .append(row.lncrna)
        .append("::")
        .append(row.interaction_type),
        properties=AnnotationNode(
            label=value_expression("lncRNA association"),
            value=row.lncrna.append(" (").append(row.interaction_type).append(")"),
            source=value_expression("LncRNADisease"),
            term=value_expression(None, logical_type=NullableType(STR)),
        ),
    ),
    name="lncdisease_annotation",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The lncdisease_annotations relation fulfils the annotation use as one "
                "long non-coding RNA the resource associates with a human gene: each row "
                "supplies one annotation, keyed by the gene, the RNA and the kind, "
                "carrying the RNA and the kind.",
                limitations=(
                    Limitation(
                        "The RNA is carried by the name the resource writes and is not "
                        "resolved onto a molecule."
                    ),
                ),
            ),
            claims=(Claim("One association row produces one annotation node."),),
        ),
    ),
)
