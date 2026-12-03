"""Bind the resource's regulatory elements to the annotation record."""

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
from project.relation.derived.oreganno_annotations.relation import (
    OregannoAnnotations,
)


rows = OregannoAnnotations.row_source()


oreganno_annotation_binding = node_binding(
    target=AnnotationNode,
    rows=rows,
    bind=lambda row: NodeValues(
        build_key=value_expression("OREGANNO:")
        .append(row.gene)
        .append("::")
        .append(row.element_type)
        .append("::")
        .append(row.pmid),
        properties=AnnotationNode(
            label=value_expression("regulatory element"),
            value=row.element_type.append(" (").append(row.pmid).append(")"),
            source=value_expression("ORegAnno"),
            term=value_expression(None, logical_type=NullableType(STR)),
        ),
    ),
    name="oreganno_annotation",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The oreganno_annotations relation fulfils the annotation use as one "
                "regulatory element the resource records near a gene: each row supplies "
                "one annotation, keyed by the gene, the element type and the "
                "publication, carrying the type and the publication.",
                limitations=(
                    Limitation(
                        "The element's coordinates and build are left; the element is "
                        "carried by its type and publication."
                    ),
                ),
            ),
            claims=(Claim("One element row produces one annotation node."),),
        ),
    ),
)
