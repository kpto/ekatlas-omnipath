"""Bind the missense-variant rows to the annotation record."""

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
from project.relation.derived.humsavar_variants.relation import (
    HumsavarVariants,
)


variants = HumsavarVariants.row_source()


humsavar_annotation_binding = node_binding(
    target=AnnotationNode,
    rows=variants,
    bind=lambda row: NodeValues(
        build_key=value_expression("HUMSAVAR:")
        .append(row.accession)
        .append("::")
        .append(row.ft_id)
        .append("::")
        .append(row.category),
        properties=AnnotationNode(
            label=value_expression("missense variant"),
            value=row.aa_change
            .append(" ")
            .append(row.category),
            source=value_expression("Humsavar"),
            term=value_expression(None, logical_type=NullableType(STR)),
        ),
    ),
    name="humsavar_variant_annotation",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The humsavar_variants relation fulfils the annotation use as one thing "
                "the resource records about a protein: each row supplies one "
                "annotation, keyed by the protein and the variant's identifier, "
                "covering every variant the file states.",
                limitations=(
                    Limitation(
                        "The amino-acid change and the variant class are the resource's "
                        "own words and are stated in no vocabulary, so the annotation "
                        "carries no term; the disease the row may state is not read."
                    ),
                ),
            ),
            claims=(Claim("One variant row produces one annotation node."),),
        ),
    ),
)
