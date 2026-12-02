"""Bind the component rows to the HAS_ANNOTATION edge."""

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
from project.relation.source.adhesome_components.components import (
    AdhesomeComponentRows,
)


components = AdhesomeComponentRows.row_source()


adhesome_has_annotation_binding = edge_binding(
    target=HasAnnotationEdge,
    rows=components,
    bind=lambda row: EdgeValues(
        build_key=value_expression("HGNC:")
        .append(row.official_symbol.alter_rows().drop_null())
        .append("::HAS_ANNOTATION::ADHESOME:")
        .append(row.official_symbol.alter_rows().drop_null())
        .append("::category"),
        source_build_key=value_expression("HGNC:").append(
            row.official_symbol.alter_rows().drop_null()
        ),
        target_build_key=value_expression("ADHESOME:")
        .append(row.official_symbol.alter_rows().drop_null())
        .append("::category"),
        properties=HasAnnotationEdge(
            score=value_expression(None, logical_type=NullableType(FLOAT))
        ),
    ),
    name="adhesome_has_annotation",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The adhesome_components relation fulfils the HAS_ANNOTATION use as "
                "the link from a protein to the category the resource places it in: "
                "each row supplies one edge, keyed by the protein and the annotation, "
                "covering every protein the resource lists.",
                limitations=(
                    Limitation(
                        "A row whose symbol is absent supplies no edge; the edge "
                        "carries no score."
                    ),
                ),
            ),
            claims=(Claim("One component row produces one HAS_ANNOTATION edge."),),
        ),
    ),
)
