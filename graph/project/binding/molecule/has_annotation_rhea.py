"""Bind the reaction participants to the HAS_ANNOTATION edge."""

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
from project.relation.derived.rhea_annotations.relation import RheaAnnotations


rows = RheaAnnotations.row_source()


rhea_has_annotation_binding = edge_binding(
    target=HasAnnotationEdge,
    rows=rows,
    bind=lambda row: EdgeValues(
        build_key=value_expression("UNIPROT:")
        .append(row.uniprot_id)
        .append("::HAS_ANNOTATION::RHEA:")
        .append(row.uniprot_id)
        .append("::")
        .append(row.rhea_id)
        .append("::")
        .append(row.direction),
        source_build_key=value_expression("UNIPROT:").append(row.uniprot_id),
        target_build_key=value_expression("RHEA:")
        .append(row.uniprot_id)
        .append("::")
        .append(row.rhea_id)
        .append("::")
        .append(row.direction),
        properties=HasAnnotationEdge(
            score=value_expression(None, logical_type=NullableType(FLOAT))
        ),
    ),
    name="rhea_has_annotation",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The rhea_annotations relation fulfils the HAS_ANNOTATION use as the "
                "link from a protein to a reaction the resource places it in: each row "
                "supplies one edge, keyed by the protein and the annotation.",
                limitations=(Limitation("The edge carries no score."),),
            ),
            claims=(Claim("One participant row produces one edge."),),
        ),
    ),
)
