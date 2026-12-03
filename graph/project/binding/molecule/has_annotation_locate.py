"""Bind the resource's localizations to the HAS_ANNOTATION edge."""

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
from project.relation.derived.locate_annotations.relation import LocateAnnotations


rows = LocateAnnotations.row_source()


locate_has_annotation_binding = edge_binding(
    target=HasAnnotationEdge,
    rows=rows,
    bind=lambda row: EdgeValues(
        build_key=value_expression("UNIPROT:")
        .append(row.accn)
        .append("::HAS_ANNOTATION::LOCATE:")
        .append(row.accn)
        .append("::")
        .append(row.location),
        source_build_key=value_expression("UNIPROT:").append(row.accn),
        target_build_key=value_expression("LOCATE:")
        .append(row.accn)
        .append("::")
        .append(row.location),
        properties=HasAnnotationEdge(
            score=value_expression(None, logical_type=NullableType(FLOAT))
        ),
    ),
    name="locate_has_annotation",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The locate_annotations relation fulfils the HAS_ANNOTATION use as the "
                "link from a protein to a location the resource states for it: each row "
                "supplies one edge, keyed by the accession and the annotation.",
                limitations=(Limitation("The edge carries no score."),),
            ),
            claims=(Claim("One protein and location row produces one edge."),),
        ),
    ),
)
