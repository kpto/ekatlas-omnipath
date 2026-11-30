"""Bind the protein-domain pairs to the HAS_ANNOTATION edge."""

from ekatlas import (
    FLOAT, BindingOptions, Claim, EdgeValues, Limitation, Meaning, NullableType,
    Purpose, edge_binding, value_expression,
)

from project.graph.molecule.has_annotation__annotation import HasAnnotationEdge
from project.relation.derived.pfam_annotations.relation import PfamAnnotations


pairs = PfamAnnotations.row_source()


pfam_has_annotation_binding = edge_binding(
    target=HasAnnotationEdge,
    rows=pairs,
    bind=lambda row: EdgeValues(
        build_key=value_expression("UNIPROT:")
        .append(row.accession)
        .append("::HAS_ANNOTATION::PFAM:")
        .append(row.accession)
        .append("::")
        .append(row.term_id),
        source_build_key=value_expression("UNIPROT:").append(row.accession),
        target_build_key=value_expression("PFAM:")
        .append(row.accession)
        .append("::")
        .append(row.term_id),
        properties=HasAnnotationEdge(
            score=value_expression(None, logical_type=NullableType(FLOAT))
        ),
    ),
    name="pfam_has_annotation",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The pfam_annotations relation fulfils the HAS_ANNOTATION use as the link "
                "from a protein to a domain it contains.",
                limitations=(Limitation("The edge states the domain, not where it sits."),),
            ),
            claims=(Claim("One pair produces one edge."),),
        ),
    ),
)
