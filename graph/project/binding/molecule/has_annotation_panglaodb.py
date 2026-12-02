"""Bind the cell-type marker rows to the HAS_ANNOTATION edge."""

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
from project.relation.source.panglaodb.markers import PanglaodbRows


rows = PanglaodbRows.row_source()


panglaodb_has_annotation_binding = edge_binding(
    target=HasAnnotationEdge,
    rows=rows,
    bind=lambda row: EdgeValues(
        build_key=value_expression("HGNC:")
        .append(row.official_gene_symbol.alter_rows().drop_null())
        .append("::HAS_ANNOTATION::PANGLAO:")
        .append(row.official_gene_symbol.alter_rows().drop_null())
        .append("::")
        .append(row.cell_type.alter_rows().drop_null()),
        source_build_key=value_expression("HGNC:").append(
            row.official_gene_symbol.alter_rows().drop_null()
        ),
        target_build_key=value_expression("PANGLAO:")
        .append(row.official_gene_symbol.alter_rows().drop_null())
        .append("::")
        .append(row.cell_type.alter_rows().drop_null()),
        properties=HasAnnotationEdge(
            score=value_expression(None, logical_type=NullableType(FLOAT))
        ),
    ),
    name="panglaodb_has_annotation",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The panglaodb_rows relation fulfils the HAS_ANNOTATION use as the link "
                "from a gene to a cell type it marks: each row supplies one edge, keyed "
                "by the gene and the annotation.",
                limitations=(Limitation("The edge carries no score."),),
            ),
            claims=(Claim("One marker row produces one HAS_ANNOTATION edge."),),
        ),
    ),
)
