"""Bind the resource's localizations to the annotation record."""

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
from project.relation.derived.locate_annotations.relation import LocateAnnotations


rows = LocateAnnotations.row_source()


locate_annotation_binding = node_binding(
    target=AnnotationNode,
    rows=rows,
    bind=lambda row: NodeValues(
        build_key=value_expression("LOCATE:")
        .append(row.accn)
        .append("::")
        .append(row.location),
        properties=AnnotationNode(
            label=value_expression("subcellular location"),
            value=row.location,
            source=value_expression("LOCATE"),
            term=value_expression(None, logical_type=NullableType(STR)),
        ),
    ),
    name="locate_annotation",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The locate_annotations relation fulfils the annotation use as one "
                "subcellular location the resource states for a protein: each row "
                "supplies one annotation, keyed by the accession and the location, "
                "carrying the location.",
                limitations=(
                    Limitation(
                        "The location is the resource's own wording and is carried as the "
                        "annotation's value, not resolved onto a vocabulary."
                    ),
                ),
            ),
            claims=(Claim("One protein and location row produces one annotation node."),),
        ),
    ),
)
