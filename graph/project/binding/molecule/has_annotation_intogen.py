"""Bind the cancer-driver rows to the HAS_ANNOTATION edge."""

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
from project.relation.source.intogen.genes import IntogenGenes


rows = IntogenGenes.row_source()


intogen_has_annotation_binding = edge_binding(
    target=HasAnnotationEdge,
    rows=rows,
    bind=lambda row: EdgeValues(
        build_key=value_expression("HGNC:")
        .append(row.symbol.alter_rows().drop_null())
        .append("::HAS_ANNOTATION::INTOGEN:")
        .append(row.symbol.alter_rows().drop_null())
        .append("::")
        .append(row.cancer_type.default_to(""))
        .append("::")
        .append(row.role.default_to("")),
        source_build_key=value_expression("HGNC:").append(
            row.symbol.alter_rows().drop_null()
        ),
        target_build_key=value_expression("INTOGEN:")
        .append(row.symbol.alter_rows().drop_null())
        .append("::")
        .append(row.cancer_type.default_to(""))
        .append("::")
        .append(row.role.default_to("")),
        properties=HasAnnotationEdge(
            score=value_expression(None, logical_type=NullableType(FLOAT))
        ),
    ),
    name="intogen_has_annotation",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The intogen_genes relation fulfils the HAS_ANNOTATION use as the link "
                "from a gene to a cancer the resource reports it as a driver in: each "
                "row supplies one edge, keyed by the symbol and the annotation.",
                limitations=(Limitation("The edge carries no score."),),
            ),
            claims=(Claim("One compendium row produces one HAS_ANNOTATION edge."),),
        ),
    ),
)
