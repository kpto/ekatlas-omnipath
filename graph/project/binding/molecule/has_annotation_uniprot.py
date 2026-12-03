"""Bind the knowledgebase's enzyme classes to the HAS_ANNOTATION edge."""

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
from project.relation.derived.uniprot_annotations.relation import UniprotAnnotations


rows = UniprotAnnotations.row_source()


uniprot_has_annotation_binding = edge_binding(
    target=HasAnnotationEdge,
    rows=rows,
    bind=lambda row: EdgeValues(
        build_key=value_expression("UNIPROT:")
        .append(row.entry)
        .append("::HAS_ANNOTATION::UNIPROTENTRY:")
        .append(row.entry)
        .append("::")
        .append(row.ec_number),
        source_build_key=value_expression("UNIPROT:").append(row.entry),
        target_build_key=value_expression("UNIPROTENTRY:")
        .append(row.entry)
        .append("::")
        .append(row.ec_number),
        properties=HasAnnotationEdge(
            score=value_expression(None, logical_type=NullableType(FLOAT))
        ),
    ),
    name="uniprot_has_annotation",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The uniprot_annotations relation fulfils the HAS_ANNOTATION use as the "
                "link from a protein to an enzyme class the knowledgebase assigns it: "
                "each row supplies one edge, keyed by the entry and the annotation.",
                limitations=(Limitation("The edge carries no score."),),
            ),
            claims=(Claim("One entry and class produces one edge."),),
        ),
    ),
)
