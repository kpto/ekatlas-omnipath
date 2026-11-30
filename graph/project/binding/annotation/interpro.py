"""Bind the protein-family pairs to the annotation record."""

from ekatlas import (
    BindingOptions, Claim, Limitation, Meaning, NodeValues, Purpose, node_binding,
    value_expression,
)

from project.graph.annotation.node import AnnotationNode
from project.relation.derived.interpro_pairs.relation import InterproPairs


pairs = InterproPairs.row_source()


interpro_annotation_binding = node_binding(
    target=AnnotationNode,
    rows=pairs,
    bind=lambda row: NodeValues(
        build_key=value_expression("INTERPRO:")
        .append(row.accession)
        .append("::")
        .append(row.term_id),
        properties=AnnotationNode(
            label=value_expression("family"),
            value=row.term_name,
            source=value_expression("InterPro"),
            term=row.term_id,
        ),
    ),
    name="interpro_family_annotation",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The interpro_pairs relation fulfils the annotation use as one family a "
                "protein's region belongs to: each row supplies one annotation, keyed by "
                "the protein and the family.",
                limitations=(Limitation("The annotation states the family, not its region."),),
            ),
            claims=(Claim("One pair produces one annotation node."),),
        ),
    ),
)
