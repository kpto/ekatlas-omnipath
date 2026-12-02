"""Bind the protein-tissue abundances to the annotation record."""

from ekatlas import (
    STR, BindingOptions, Claim, Limitation, Meaning, NodeValues, NullableType,
    Purpose, node_binding, value_expression,
)

from project.graph.annotation.node import AnnotationNode
from project.relation.derived.proteomemap_abundances.relation import (
    ProteomeMapAbundances,
)


abundances = ProteomeMapAbundances.row_source()


proteomemap_annotation_binding = node_binding(
    target=AnnotationNode,
    rows=abundances,
    bind=lambda row: NodeValues(
        build_key=value_expression("PROTEOMEMAP:")
        .append(row.accession)
        .append("::")
        .append(row.tissue),
        properties=AnnotationNode(
            label=value_expression("expression"),
            value=row.value,
            source=value_expression("ProteomeMap"),
            term=value_expression(None, logical_type=NullableType(STR)),
        ),
    ),
    name="proteomemap_expression_annotation",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The proteomemap_abundances relation fulfils the annotation use as one thing the resource states about a protein: each row supplies one annotation, keyed by the protein and the tissue, covering every abundance the matrix states.",
                limitations=(
                    Limitation("The abundance is the resource's own measurement and is stated in no vocabulary, so the annotation carries no term."),
                ),
            ),
            claims=(Claim("One abundance row produces one annotation node."),),
        ),
    ),
)
