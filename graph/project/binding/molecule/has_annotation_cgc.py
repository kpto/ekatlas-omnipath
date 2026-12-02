"""Bind the cancer gene rows to the HAS_ANNOTATION edge."""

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
from project.relation.source.cgc.genes import CgcGenes


genes = CgcGenes.row_source()


cgc_has_annotation_binding = edge_binding(
    target=HasAnnotationEdge,
    rows=genes,
    bind=lambda row: EdgeValues(
        build_key=value_expression("HGNC:")
        .append(row.gene_symbol.alter_rows().drop_null())
        .append("::HAS_ANNOTATION::CGC:")
        .append(row.gene_symbol.alter_rows().drop_null()),
        source_build_key=value_expression("HGNC:").append(
            row.gene_symbol.alter_rows().drop_null()
        ),
        target_build_key=value_expression("CGC:").append(
            row.gene_symbol.alter_rows().drop_null()
        ),
        properties=HasAnnotationEdge(
            score=value_expression(None, logical_type=NullableType(FLOAT))
        ),
    ),
    name="cgc_has_annotation",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The cgc_rows relation fulfils the HAS_ANNOTATION use as the link from a "
                "gene to what the census asserts about it: each row supplies one edge, "
                "keyed by the gene and the annotation.",
                limitations=(Limitation("The edge carries no score."),),
            ),
            claims=(Claim("One cancer gene row produces one HAS_ANNOTATION edge."),),
        ),
    ),
)
