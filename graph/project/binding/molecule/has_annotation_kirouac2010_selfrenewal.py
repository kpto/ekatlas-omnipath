"""Bind the self-renewal rows to the HAS_ANNOTATION edge."""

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
from project.relation.source.kirouac2010_selfrenewal.rows import KirouacSelfRenewal


rows = KirouacSelfRenewal.row_source()


kirouac_selfrenewal_has_annotation_binding = edge_binding(
    target=HasAnnotationEdge,
    rows=rows,
    bind=lambda row: EdgeValues(
        build_key=value_expression("HGNC:")
        .append(row.symbol.alter_rows().drop_null())
        .append("::HAS_ANNOTATION::KIROUAC2010_SELF_RENEWAL:")
        .append(row.symbol.alter_rows().drop_null()),
        source_build_key=value_expression("HGNC:").append(
            row.symbol.alter_rows().drop_null()
        ),
        target_build_key=value_expression("KIROUAC2010_SELF_RENEWAL:").append(
            row.symbol.alter_rows().drop_null()
        ),
        properties=HasAnnotationEdge(
            score=value_expression(None, logical_type=NullableType(FLOAT))
        ),
    ),
    name="kirouac_selfrenewal_has_annotation",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The kirouac_selfrenewal relation fulfils the HAS_ANNOTATION use as "
                "the link from a gene to the self-renewal annotation about it: each row "
                "supplies one edge, keyed by the gene and the annotation.",
                limitations=(Limitation("The edge carries no score."),),
            ),
            claims=(Claim("One gene row produces one edge."),),
        ),
    ),
)
