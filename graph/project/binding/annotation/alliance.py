"""Bind the alliance's ortholog pairs to the annotation record."""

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
from project.relation.derived.alliance_ortholog_annotations.relation import (
    AllianceOrthologAnnotations,
)


rows = AllianceOrthologAnnotations.row_source()


alliance_annotation_binding = node_binding(
    target=AnnotationNode,
    rows=rows,
    bind=lambda row: NodeValues(
        build_key=value_expression("ALLIANCE:")
        .append(row.symbol)
        .append("::")
        .append(row.ortholog)
        .append("::")
        .append(row.ortholog_species),
        properties=AnnotationNode(
            label=value_expression("ortholog"),
            value=row.ortholog.append(" (").append(row.ortholog_species).append(")"),
            source=value_expression("Alliance"),
            term=value_expression(None, logical_type=NullableType(STR)),
        ),
    ),
    name="alliance_annotation",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The alliance_ortholog_annotations relation fulfils the annotation use "
                "as one ortholog the alliance states for a human gene: each row supplies "
                "one annotation, keyed by the gene, the ortholog and its species, "
                "carrying the ortholog and its species.",
                limitations=(
                    Limitation(
                        "The ortholog is another species' gene, carried as the "
                        "annotation's value and not resolved onto a molecule."
                    ),
                ),
            ),
            claims=(Claim("One ortholog pair produces one annotation node."),),
        ),
    ),
)
