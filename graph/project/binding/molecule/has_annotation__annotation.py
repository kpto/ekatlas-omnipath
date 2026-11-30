"""Bind the association rows to the HAS_ANNOTATION edge."""

from ekatlas import (
    BindingOptions,
    Claim,
    EdgeValues,
    Limitation,
    Meaning,
    Purpose,
    edge_binding,
    value_expression,
)

from project.graph.molecule.has_annotation__annotation import HasAnnotationEdge
from project.relation.source.disgenet.gene_disease import DisgenetAssociations


associations = DisgenetAssociations.row_source()


has_annotation_binding = edge_binding(
    target=HasAnnotationEdge,
    rows=associations,
    bind=lambda row: EdgeValues(
        build_key=value_expression("DISGENET:")
        .append(row.diseaseid.alter_rows().drop_null())
        .append("::")
        .append(row.geneid.alter_rows().drop_null())
        .append("::")
        .append(row.source.alter_rows().drop_null()),
        source_build_key=value_expression("ENTREZ:").append(
            row.geneid.alter_rows().drop_null()
        ),
        target_build_key=value_expression("DISGENET:")
        .append(row.diseaseid.alter_rows().drop_null())
        .append("::")
        .append(row.geneid.alter_rows().drop_null())
        .append("::")
        .append(row.source.alter_rows().drop_null()),
        properties=HasAnnotationEdge(score=row.score),
    ),
    name="disgenet_has_annotation",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The gene_disease relation fulfils the HAS_ANNOTATION use as the link "
                "from the molecule to the annotation about it: each row supplies one "
                "edge, keyed by the disease, the molecule and the curation, covering "
                "every association the source states and carrying the source's own "
                "score.",
                limitations=(
                    Limitation(
                        "A row whose molecule or disease identifier is absent supplies "
                        "no edge."
                    ),
                ),
            ),
            claims=(Claim("One association row produces one HAS_ANNOTATION edge."),),
        ),
    ),
)
