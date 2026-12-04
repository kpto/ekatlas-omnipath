"""Bind the RNA-component rows to the HAS_ANNOTATION edge."""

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
from project.relation.derived.lncrnadb_annotations.relation import (
    LncrnadbAnnotations,
)


rows = LncrnadbAnnotations.row_source()


lncrnadb_has_annotation_binding = edge_binding(
    target=HasAnnotationEdge,
    rows=rows,
    bind=lambda row: EdgeValues(
        build_key=value_expression("HGNC:")
        .append(row.lncrna)
        .append("::HAS_ANNOTATION::LNCRNADB:")
        .append(row.lncrna)
        .append("::")
        .append(row.component)
        .append("::")
        .append(row.pubmed),
        source_build_key=value_expression("HGNC:").append(row.lncrna),
        target_build_key=value_expression("LNCRNADB:")
        .append(row.lncrna)
        .append("::")
        .append(row.component)
        .append("::")
        .append(row.pubmed),
        properties=HasAnnotationEdge(
            score=value_expression(None, logical_type=NullableType(FLOAT))
        ),
    ),
    name="lncrnadb_has_annotation",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The lncrnadb_annotations relation fulfils the HAS_ANNOTATION use as "
                "the link from a human long non-coding RNA to the component the database "
                "associates with it: each row supplies one edge, keyed by the RNA and "
                "the annotation.",
                limitations=(Limitation("The edge carries no score."),),
            ),
            claims=(Claim("One association row produces one edge."),),
        ),
    ),
)
