"""Bind the reported pathway regulations to the HAS_ANNOTATION edge."""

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
from project.relation.derived.cpad_regulations.relation import CpadRegulations


rows = CpadRegulations.row_source()


cpad_has_annotation_binding = edge_binding(
    target=HasAnnotationEdge,
    rows=rows,
    bind=lambda row: EdgeValues(
        build_key=value_expression("HGNC:")
        .append(row.regulator)
        .append("::HAS_ANNOTATION::CPAD:")
        .append(row.regulator)
        .append("::")
        .append(row.pathway)
        .append("::")
        .append(row.regulation_type)
        .append("::")
        .append(row.cancer)
        .append("::")
        .append(row.pmid),
        source_build_key=value_expression("HGNC:").append(row.regulator),
        target_build_key=value_expression("CPAD:")
        .append(row.regulator)
        .append("::")
        .append(row.pathway)
        .append("::")
        .append(row.regulation_type)
        .append("::")
        .append(row.cancer)
        .append("::")
        .append(row.pmid),
        properties=HasAnnotationEdge(
            score=value_expression(None, logical_type=NullableType(FLOAT))
        ),
    ),
    name="cpad_has_annotation",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The cpad_regulations relation fulfils the HAS_ANNOTATION use as the "
                "link from a gene to the pathway regulation a study reports about it: "
                "each row supplies one edge, keyed by the gene and the annotation.",
                limitations=(
                    Limitation(
                        "The edge is stated only for a regulator the graph already names "
                        "as a gene."
                    ),
                ),
            ),
            claims=(Claim("One regulation row produces one edge."),),
        ),
    ),
)
