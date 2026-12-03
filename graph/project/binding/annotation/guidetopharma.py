"""Bind the guide's ligand-target pairs to the annotation record."""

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
from project.relation.derived.guidetopharma_annotations.relation import (
    GuidetopharmaAnnotations,
)


rows = GuidetopharmaAnnotations.row_source()


guidetopharma_annotation_binding = node_binding(
    target=AnnotationNode,
    rows=rows,
    bind=lambda row: NodeValues(
        build_key=value_expression("GTP:")
        .append(row.target_gene)
        .append("::")
        .append(row.ligand)
        .append("::")
        .append(row.action),
        properties=AnnotationNode(
            label=value_expression("ligand interaction"),
            value=row.ligand.append(" (").append(row.action).append(")"),
            source=value_expression("GtoPdb"),
            term=value_expression(None, logical_type=NullableType(STR)),
        ),
    ),
    name="guidetopharma_annotation",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The guidetopharma_annotations relation fulfils the annotation use as "
                "one ligand and action the guide associates with a target gene: each row "
                "supplies one annotation, keyed by the gene, the ligand and the action, "
                "carrying the ligand and the action.",
                limitations=(
                    Limitation(
                        "The ligand and its action are the guide's own words and are "
                        "carried as the annotation's value."
                    ),
                ),
            ),
            claims=(Claim("One ligand-target pair produces one annotation node."),),
        ),
    ),
)
