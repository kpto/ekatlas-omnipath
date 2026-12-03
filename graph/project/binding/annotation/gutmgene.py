"""Bind the recorded microbe-to-gene effects to the annotation record."""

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
from project.relation.derived.gutmgene_annotations.relation import (
    GutmgeneAnnotations,
)


rows = GutmgeneAnnotations.row_source()


gutmgene_annotation_binding = node_binding(
    target=AnnotationNode,
    rows=rows,
    bind=lambda row: NodeValues(
        build_key=value_expression("GUTMGENE:")
        .append(row.gene_id)
        .append("::")
        .append(row.gut_microbiota)
        .append("::")
        .append(row.alteration)
        .append("::")
        .append(row.pmid),
        properties=AnnotationNode(
            label=value_expression("gut microbiota effect"),
            value=row.gut_microbiota.append(" (").append(row.alteration).append(")"),
            source=value_expression("GutMGene"),
            term=value_expression(None, logical_type=NullableType(STR)),
        ),
    ),
    name="gutmgene_annotation",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The gutmgene_annotations relation fulfils the annotation use as one "
                "recorded effect of a gut microbe on a host gene: each row supplies one "
                "annotation, keyed by the gene, the microbe, the alteration and the "
                "study, carrying the microbe and the direction.",
                limitations=(
                    Limitation(
                        "The microbe and the direction are the resource's own words and "
                        "are carried as the annotation's value, not resolved onto a "
                        "taxonomy term."
                    ),
                ),
            ),
            claims=(Claim("One recorded effect produces one annotation node."),),
        ),
    ),
)
