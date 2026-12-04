"""Bind the domain-region rows to the HAS_ANNOTATION edge."""

from ekatlas import (
    FLOAT,
    BindingOptions,
    Claim,
    EdgeValues,
    Limitation,
    Meaning,
    NullableType,
    Purpose,
    edge_binding,
    value_expression,
)

from project.graph.molecule.has_annotation__annotation import HasAnnotationEdge
from project.relation.derived.pfam_domain_annotations.relation import (
    PfamDomainAnnotations,
)


rows = PfamDomainAnnotations.row_source()


pfam_regions_has_annotation_binding = edge_binding(
    target=HasAnnotationEdge,
    rows=rows,
    bind=lambda row: EdgeValues(
        build_key=value_expression("UNIPROT:")
        .append(row.accession.alter_rows().drop_null())
        .append("::HAS_ANNOTATION::PFAM_REGION:")
        .append(row.accession.alter_rows().drop_null())
        .append("::")
        .append(row.term_id.alter_rows().drop_null()),
        source_build_key=value_expression("UNIPROT:").append(
            row.accession.alter_rows().drop_null()
        ),
        target_build_key=value_expression("PFAM_REGION:")
        .append(row.accession.alter_rows().drop_null())
        .append("::")
        .append(row.term_id.alter_rows().drop_null()),
        properties=HasAnnotationEdge(
            score=value_expression(None, logical_type=NullableType(FLOAT))
        ),
    ),
    name="pfam_regions_has_annotation",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The pfam_domain_annotations relation fulfils the HAS_ANNOTATION use as "
                "the link from a protein to the family it matches: each row supplies one "
                "edge, keyed by the protein and the annotation.",
                limitations=(Limitation("The edge carries no score."),),
            ),
            claims=(Claim("One domain row produces one edge."),),
        ),
    ),
)
