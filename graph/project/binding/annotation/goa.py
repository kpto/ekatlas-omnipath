"""Bind the function annotations to the annotation record."""

from ekatlas import (
    BindingOptions, Claim, Limitation, Meaning, NodeValues, Purpose, node_binding,
    value_expression,
)

from project.graph.annotation.node import AnnotationNode
from project.relation.derived.goa_pairs.relation import GoaPairs


pairs = GoaPairs.row_source()


goa_annotation_binding = node_binding(
    target=AnnotationNode,
    rows=pairs,
    bind=lambda row: NodeValues(
        build_key=value_expression("GOA:")
        .append(row.accession)
        .append("::")
        .append(row.go_id),
        properties=AnnotationNode(
            label=row.aspect.default_to("")
            .replace("P", "biological process")
            .replace("F", "molecular function")
            .replace("C", "cellular component"),
            value=row.term_name,
            source=value_expression("GOA"),
            term=row.go_id,
        ),
    ),
    name="goa_function_annotation",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The goa_pairs relation fulfils the annotation use as one thing the "
                "consortium states about a protein: each row supplies one annotation, "
                "keyed by the protein and the term, covering every positive association "
                "whose term the vocabulary publishes.",
                limitations=(
                    Limitation(
                        "The annotation states the term and the aspect; the evidence code "
                        "and the reference are not carried."
                    ),
                ),
            ),
            claims=(Claim("One annotation row produces one annotation node."),),
        ),
    ),
)
