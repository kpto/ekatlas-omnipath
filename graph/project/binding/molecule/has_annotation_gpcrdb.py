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
from project.relation.source.gpcrdb.receptors import GpcrdbReceptors


rows = GpcrdbReceptors.row_source()


gpcrdb_has_annotation_binding = edge_binding(
    target=HasAnnotationEdge,
    rows=rows,
    bind=lambda row: EdgeValues(
        build_key=value_expression("UNIPROT:")
        .append(row.uniprot.alter_rows().drop_null())
        .append("::HAS_ANNOTATION::GPCR:")
        .append(row.uniprot.alter_rows().drop_null())
        .append("::")
        .append(row.family_id.alter_rows().drop_null()),
        source_build_key=value_expression("UNIPROT:").append(
            row.uniprot.alter_rows().drop_null()
        ),
        target_build_key=value_expression("GPCR:")
        .append(row.uniprot.alter_rows().drop_null())
        .append("::")
        .append(row.family_id.alter_rows().drop_null()),
        properties=HasAnnotationEdge(
            score=value_expression(None, logical_type=NullableType(FLOAT))
        ),
    ),
    name="gpcrdb_has_annotation",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The gpcrdb_receptors relation fulfils the HAS_ANNOTATION use as the "
                "link from a receptor to the family the resource places it in: each "
                "row supplies one edge, keyed by the accession and the annotation.",
                limitations=(Limitation("The edge carries no score."),),
            ),
            claims=(Claim("One receptor row produces one edge."),),
        ),
    ),
)
