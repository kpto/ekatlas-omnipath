"""Bind the knowledgebase's enzyme classes to the annotation record."""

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
from project.relation.derived.uniprot_annotations.relation import UniprotAnnotations


rows = UniprotAnnotations.row_source()


uniprot_annotation_binding = node_binding(
    target=AnnotationNode,
    rows=rows,
    bind=lambda row: NodeValues(
        build_key=value_expression("UNIPROTENTRY:")
        .append(row.entry)
        .append("::")
        .append(row.ec_number),
        properties=AnnotationNode(
            label=value_expression("enzyme class"),
            value=row.ec_number,
            source=value_expression("UniProt"),
            term=value_expression(None, logical_type=NullableType(STR)),
        ),
    ),
    name="uniprot_annotation",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The uniprot_annotations relation fulfils the annotation use as one "
                "enzyme class the knowledgebase assigns a protein: each row supplies one "
                "annotation, keyed by the entry and the class, carrying the class.",
                limitations=(
                    Limitation(
                        "The class is the knowledgebase's own code and is carried as the "
                        "annotation's value, not resolved onto a vocabulary."
                    ),
                ),
            ),
            claims=(Claim("One entry and class produces one annotation node."),),
        ),
    ),
)
