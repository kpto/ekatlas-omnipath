"""Bind the resource's pathway weights to the HAS_ANNOTATION edge."""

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
from project.relation.source.progeny.model import ProgenyRows


rows = ProgenyRows.row_source()


progeny_has_annotation_binding = edge_binding(
    target=HasAnnotationEdge,
    rows=rows,
    bind=lambda row: EdgeValues(
        build_key=value_expression("HGNC:")
        .append(row.gene.alter_rows().drop_null())
        .append("::HAS_ANNOTATION::PROGENY:")
        .append(row.gene.alter_rows().drop_null())
        .append("::")
        .append(row.pathway.alter_rows().drop_null()),
        source_build_key=value_expression("HGNC:").append(
            row.gene.alter_rows().drop_null()
        ),
        target_build_key=value_expression("PROGENY:")
        .append(row.gene.alter_rows().drop_null())
        .append("::")
        .append(row.pathway.alter_rows().drop_null()),
        properties=HasAnnotationEdge(score=row.weight),
    ),
    name="progeny_has_annotation",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The progeny_rows relation fulfils the HAS_ANNOTATION use as the link "
                "from a gene to the pathway it contributes to: each row supplies one "
                "edge, keyed by the gene and the annotation, carrying the weight.",
                limitations=(
                    Limitation(
                        "The edge carries the resource's own model weight and no "
                        "direction: a weight is a coefficient, not an effect."
                    ),
                ),
            ),
            claims=(Claim("One gene and pathway row produces one edge."),),
        ),
    ),
)
