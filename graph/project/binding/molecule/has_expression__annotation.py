"""Bind the expression rows to the HAS_EXPRESSION edge."""

from ekatlas import (
    BindingOptions, Claim, EdgeValues, Limitation, Meaning, Purpose,
    edge_binding, value_expression,
)

from project.graph.molecule.has_expression__annotation import HasExpressionEdge
from project.relation.source.proteinatlas.expression import ProteinAtlasExpression


rows = ProteinAtlasExpression.row_source()


has_expression_binding = edge_binding(
    target=HasExpressionEdge,
    rows=rows,
    bind=lambda row: EdgeValues(
        build_key=value_expression("PROTEINATLAS:")
        .append(row.gene.alter_rows().drop_null())
        .append("::")
        .append(row.tissue.alter_rows().drop_null())
        .append("::")
        .append(row.cell_type.alter_rows().drop_null()),
        source_build_key=value_expression("HGNC:").append(
            row.gene.alter_rows().drop_null()
        ),
        target_build_key=value_expression("PROTEINATLAS:")
        .append(row.gene.alter_rows().drop_null())
        .append("::")
        .append(row.tissue.alter_rows().drop_null())
        .append("::")
        .append(row.cell_type.alter_rows().drop_null()),
        properties=HasExpressionEdge(),
    ),
    name="proteinatlas_has_expression",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The expression relation fulfils the HAS_EXPRESSION use as the link from a gene to the tissue it was stained in: each row supplies one edge, keyed by the gene, the tissue and the cell type, covering every row the atlas states.",
                limitations=(Limitation("A row whose gene or tissue is absent supplies no edge."),),
            ),
            claims=(Claim("One expression row produces one edge."),),
        ),
    ),
)
