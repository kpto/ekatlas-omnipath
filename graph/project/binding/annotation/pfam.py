"""Bind the protein-domain pairs to the annotation record."""

from ekatlas import (
    BindingOptions, Claim, Limitation, Meaning, NodeValues, Purpose, node_binding,
    value_expression,
)

from project.graph.annotation.node import AnnotationNode
from project.relation.derived.pfam_annotations.relation import PfamAnnotations


pairs = PfamAnnotations.row_source()


pfam_annotation_binding = node_binding(
    target=AnnotationNode,
    rows=pairs,
    bind=lambda row: NodeValues(
        build_key=value_expression("PFAM:").append(row.accession).append("::").append(row.term_id),
        properties=AnnotationNode(
            label=value_expression("domain"),
            value=row.term_name,
            source=value_expression("Pfam"),
            term=row.term_id,
        ),
    ),
    name="pfam_domain_annotation",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The pfam_annotations relation fulfils the annotation use as one domain a "
                "protein contains: each row supplies one annotation, keyed by the protein "
                "and the domain.",
                limitations=(Limitation("The annotation states the domain, not its residue range."),),
            ),
            claims=(Claim("One pair produces one annotation node."),),
        ),
    ),
)
