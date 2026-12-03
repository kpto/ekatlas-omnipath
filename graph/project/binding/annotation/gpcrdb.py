"""Bind the resource's receptors to the annotation record."""

from ekatlas import (
    STR,
    BindingOptions,
    Claim,
    Limitation,
    Meaning,
    NodeValues,
    NullableType,
    Purpose,
    node_binding,
    value_expression,
)

from project.graph.annotation.node import AnnotationNode
from project.relation.source.gpcrdb.receptors import GpcrdbReceptors


rows = GpcrdbReceptors.row_source()


gpcrdb_annotation_binding = node_binding(
    target=AnnotationNode,
    rows=rows,
    bind=lambda row: NodeValues(
        build_key=value_expression("GPCR:")
        .append(row.uniprot.alter_rows().drop_null())
        .append("::")
        .append(row.family_id.alter_rows().drop_null()),
        properties=AnnotationNode(
            label=value_expression("GPCR family"),
            value=row.family,
            source=value_expression("GPCRdb"),
            term=value_expression(None, logical_type=NullableType(STR)),
        ),
    ),
    name="gpcrdb_annotation",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The gpcrdb_receptors relation fulfils the annotation use as the "
                "receptor family the resource places a receptor in: each row supplies "
                "one annotation, keyed by the accession and the family, carrying the "
                "family's name.",
                limitations=(
                    Limitation(
                        "The family is the resource's own class and is carried as the "
                        "annotation's value, not resolved onto a vocabulary."
                    ),
                ),
            ),
            claims=(Claim("One receptor row produces one annotation node."),),
        ),
    ),
)
