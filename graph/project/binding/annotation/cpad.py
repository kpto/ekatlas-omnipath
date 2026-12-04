"""Bind the reported pathway regulations to the annotation record."""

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
from project.relation.derived.cpad_regulations.relation import CpadRegulations


rows = CpadRegulations.row_source()


cpad_annotation_binding = node_binding(
    target=AnnotationNode,
    rows=rows,
    bind=lambda row: NodeValues(
        build_key=value_expression("CPAD:")
        .append(row.regulator)
        .append("::")
        .append(row.pathway)
        .append("::")
        .append(row.regulation_type)
        .append("::")
        .append(row.cancer)
        .append("::")
        .append(row.pmid),
        properties=AnnotationNode(
            label=value_expression("pathway regulation"),
            value=row.pathway.append(" (")
            .append(row.regulation_type)
            .append(", ")
            .append(row.cancer)
            .append(")"),
            source=value_expression("CPAD"),
            term=value_expression(None, logical_type=NullableType(STR)),
        ),
    ),
    name="cpad_annotation",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The cpad_regulations relation fulfils the annotation use as one "
                "pathway a study reports a gene regulating: each row supplies one "
                "annotation, keyed by the gene, the pathway and the citation, carrying "
                "the direction and the cancer.",
                limitations=(
                    Limitation(
                        "The annotation carries the resource's own pathway name; the "
                        "KEGG identifier it states is not carried."
                    ),
                ),
            ),
            claims=(Claim("One regulation row produces one annotation node."),),
        ),
    ),
)
