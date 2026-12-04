"""Bind the domain-region rows to the annotation record."""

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
from project.relation.derived.pfam_domain_annotations.relation import (
    PfamDomainAnnotations,
)


rows = PfamDomainAnnotations.row_source()


pfam_region_annotation_binding = node_binding(
    target=AnnotationNode,
    rows=rows,
    bind=lambda row: NodeValues(
        build_key=value_expression("PFAM_REGION:")
        .append(row.accession.alter_rows().drop_null())
        .append("::")
        .append(row.term_id.alter_rows().drop_null()),
        properties=AnnotationNode(
            label=value_expression("domain"),
            value=row.term_id,
            source=value_expression("Pfam regions"),
            term=row.published_term,
        ),
    ),
    name="pfam_region_annotation",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The pfam_domain_annotations relation fulfils the annotation use as one "
                "family a protein matches: each row supplies one annotation, keyed by "
                "the protein and the family, carrying the accession as its value and, "
                "where the graph publishes the family, the term that names it.",
                limitations=(
                    Limitation(
                        "The table states the family accession and no name, so the "
                        "annotation carries the accession; a family the graph does not "
                        "publish leaves the term unstated."
                    ),
                ),
            ),
            claims=(Claim("One domain row produces one annotation node."),),
        ),
    ),
)
