"""Bind the alliance's ortholog pairs to the HAS_ANNOTATION edge."""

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
from project.relation.derived.alliance_ortholog_annotations.relation import (
    AllianceOrthologAnnotations,
)


rows = AllianceOrthologAnnotations.row_source()


alliance_has_annotation_binding = edge_binding(
    target=HasAnnotationEdge,
    rows=rows,
    bind=lambda row: EdgeValues(
        build_key=value_expression("HGNC:")
        .append(row.symbol)
        .append("::HAS_ANNOTATION::ALLIANCE:")
        .append(row.symbol)
        .append("::")
        .append(row.ortholog)
        .append("::")
        .append(row.ortholog_species),
        source_build_key=value_expression("HGNC:").append(row.symbol),
        target_build_key=value_expression("ALLIANCE:")
        .append(row.symbol)
        .append("::")
        .append(row.ortholog)
        .append("::")
        .append(row.ortholog_species),
        properties=HasAnnotationEdge(
            score=value_expression(None, logical_type=NullableType(FLOAT))
        ),
    ),
    name="alliance_has_annotation",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The alliance_ortholog_annotations relation fulfils the HAS_ANNOTATION "
                "use as the link from a human gene to an ortholog the alliance states "
                "for it: each row supplies one edge, keyed by the gene and the "
                "annotation.",
                limitations=(Limitation("The edge carries no score."),),
            ),
            claims=(Claim("One ortholog pair produces one edge."),),
        ),
    ),
)
