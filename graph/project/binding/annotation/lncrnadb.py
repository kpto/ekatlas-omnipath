"""Bind the RNA-component rows to the annotation record."""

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
from project.relation.derived.lncrnadb_annotations.relation import (
    LncrnadbAnnotations,
)


rows = LncrnadbAnnotations.row_source()


lncrnadb_annotation_binding = node_binding(
    target=AnnotationNode,
    rows=rows,
    bind=lambda row: NodeValues(
        build_key=value_expression("LNCRNADB:")
        .append(row.lncrna)
        .append("::")
        .append(row.component)
        .append("::")
        .append(row.pubmed),
        properties=AnnotationNode(
            label=value_expression("lncRNA association"),
            value=row.component.append(" (").append(row.component_type).append(")"),
            source=value_expression("lncRNAdb"),
            term=value_expression(None, logical_type=NullableType(STR)),
        ),
    ),
    name="lncrnadb_annotation",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The lncrnadb_annotations relation fulfils the annotation use as one "
                "component the database associates with a human long non-coding RNA: "
                "each row supplies one annotation, keyed by the RNA, the component and "
                "the citation, carrying the component.",
                limitations=(
                    Limitation(
                        "The component is the name the database writes and is carried as "
                        "stated, not resolved onto a molecule."
                    ),
                    Limitation(
                        "The free-text statement and the citation are carried in the "
                        "key, not as a property."
                    ),
                ),
            ),
            claims=(Claim("One association row produces one annotation node."),),
        ),
    ),
)
