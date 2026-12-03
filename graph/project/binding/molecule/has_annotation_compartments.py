"""Bind the resource's localization rows to the HAS_ANNOTATION edge."""

from ekatlas import (
    BindingOptions,
    Claim,
    EdgeValues,
    Limitation,
    Meaning,
    Purpose,
    edge_binding,
    value_expression,
)

from project.graph.molecule.has_annotation__annotation import HasAnnotationEdge
from project.relation.source.compartments.human import CompartmentsHumanRows


rows = CompartmentsHumanRows.row_source()


compartments_has_annotation_binding = edge_binding(
    target=HasAnnotationEdge,
    rows=rows,
    bind=lambda row: EdgeValues(
        build_key=value_expression("HGNC:")
        .append(row.symbol.alter_rows().drop_null())
        .append("::HAS_ANNOTATION::COMPARTMENTS:")
        .append(row.symbol.alter_rows().drop_null())
        .append("::")
        .append(row.go_id.alter_rows().drop_null()),
        source_build_key=value_expression("HGNC:").append(
            row.symbol.alter_rows().drop_null()
        ),
        target_build_key=value_expression("COMPARTMENTS:")
        .append(row.symbol.alter_rows().drop_null())
        .append("::")
        .append(row.go_id.alter_rows().drop_null()),
        properties=HasAnnotationEdge(score=row.score),
    ),
    name="compartments_has_annotation",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The compartments_human_rows relation fulfils the HAS_ANNOTATION use "
                "as the link from a protein to a component the resource states for it: "
                "each row supplies one edge, keyed by the protein and the annotation, "
                "carrying the resource's confidence.",
                limitations=(
                    Limitation(
                        "The edge carries the resource's own integrated confidence and "
                        "no direction: a component is stated about a protein, not acted "
                        "on by it."
                    ),
                ),
            ),
            claims=(Claim("One protein and term row produces one edge."),),
        ),
    ),
)
