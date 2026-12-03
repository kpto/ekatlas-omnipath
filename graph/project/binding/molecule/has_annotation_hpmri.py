"""Bind the resource's receptors to the HAS_ANNOTATION edge."""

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
from project.relation.source.hpmri.receptors import HpmriReceptors


rows = HpmriReceptors.row_source()


hpmri_has_annotation_binding = edge_binding(
    target=HasAnnotationEdge,
    rows=rows,
    bind=lambda row: EdgeValues(
        build_key=value_expression("ENTREZ:")
        .append(row.entrez.alter_rows().drop_null())
        .append("::HAS_ANNOTATION::HPMR:")
        .append(row.entrez.alter_rows().drop_null())
        .append("::")
        .append(row.family.default_to("")),
        source_build_key=value_expression("ENTREZ:").append(
            row.entrez.alter_rows().drop_null()
        ),
        target_build_key=value_expression("HPMR:")
        .append(row.entrez.alter_rows().drop_null())
        .append("::")
        .append(row.family.default_to("")),
        properties=HasAnnotationEdge(
            score=value_expression(None, logical_type=NullableType(FLOAT))
        ),
    ),
    name="hpmri_has_annotation",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The hpmri_receptors relation fulfils the HAS_ANNOTATION use as the "
                "link from a gene to the family the resource places it in: each row "
                "supplies one edge, keyed by the gene's identifier and the annotation.",
                limitations=(Limitation("The edge carries no score."),),
            ),
            claims=(Claim("One receptor row produces one edge."),),
        ),
    ),
)
