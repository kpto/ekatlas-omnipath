"""Bind the protein-classification rows to the HAS_ANNOTATION edge."""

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
from project.relation.source.almen2009.classes import Almen2009Rows


rows = Almen2009Rows.row_source()


almen2009_has_annotation_binding = edge_binding(
    target=HasAnnotationEdge,
    rows=rows,
    bind=lambda row: EdgeValues(
        build_key=value_expression("IPI:")
        .append(row.ipi_accession.alter_rows().drop_null())
        .append("::HAS_ANNOTATION::ALMEN2009:")
        .append(row.ipi_accession.alter_rows().drop_null()),
        source_build_key=value_expression("IPI:").append(
            row.ipi_accession.alter_rows().drop_null()
        ),
        target_build_key=value_expression("ALMEN2009:").append(
            row.ipi_accession.alter_rows().drop_null()
        ),
        properties=HasAnnotationEdge(
            score=value_expression(None, logical_type=NullableType(FLOAT))
        ),
    ),
    name="almen2009_has_annotation",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The almen2009_rows relation fulfils the HAS_ANNOTATION use as the link "
                "from a protein to its class: each row supplies one edge, keyed by the "
                "identifier and the annotation.",
                limitations=(Limitation("The edge carries no score."),),
            ),
            claims=(Claim("One classification row produces one HAS_ANNOTATION edge."),),
        ),
    ),
)
