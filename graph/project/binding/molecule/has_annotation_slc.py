"""Bind the carrier-substrate rows to the HAS_ANNOTATION edge."""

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
from project.relation.derived.slc_substrates.relation import SlcSubstrates


rows = SlcSubstrates.row_source()


slc_has_annotation_binding = edge_binding(
    target=HasAnnotationEdge,
    rows=rows,
    bind=lambda row: EdgeValues(
        build_key=value_expression("HGNC:")
        .append(row.hgnc_symbol.alter_rows().drop_null())
        .append("::HAS_ANNOTATION::SLC:")
        .append(row.hgnc_symbol.alter_rows().drop_null())
        .append("::")
        .append(row.chebi_id.alter_rows().drop_null()),
        source_build_key=value_expression("HGNC:").append(
            row.hgnc_symbol.alter_rows().drop_null()
        ),
        target_build_key=value_expression("SLC:")
        .append(row.hgnc_symbol.alter_rows().drop_null())
        .append("::")
        .append(row.chebi_id.alter_rows().drop_null()),
        properties=HasAnnotationEdge(
            score=value_expression(None, logical_type=NullableType(FLOAT))
        ),
    ),
    name="slc_has_annotation",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The slc_substrates relation fulfils the HAS_ANNOTATION use as the link "
                "from a carrier to a substrate the resource states for it: each row "
                "supplies one edge, keyed by the carrier and the annotation.",
                limitations=(Limitation("The edge carries no score."),),
            ),
            claims=(Claim("One carrier-substrate row produces one HAS_ANNOTATION edge."),),
        ),
    ),
)
