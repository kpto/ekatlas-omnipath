"""Bind the topology rows to the HAS_ANNOTATION edge."""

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
from project.relation.source.phobius.topology import PhobiusRows


rows = PhobiusRows.row_source()


phobius_has_annotation_binding = edge_binding(
    target=HasAnnotationEdge,
    rows=rows,
    bind=lambda row: EdgeValues(
        build_key=value_expression("UNIPROT:")
        .append(row.uniprot_ac.alter_rows().drop_null())
        .append("::HAS_ANNOTATION::PHOBIUS:")
        .append(row.uniprot_ac.alter_rows().drop_null()),
        source_build_key=value_expression("UNIPROT:").append(
            row.uniprot_ac.alter_rows().drop_null()
        ),
        target_build_key=value_expression("PHOBIUS:").append(
            row.uniprot_ac.alter_rows().drop_null()
        ),
        properties=HasAnnotationEdge(
            score=value_expression(None, logical_type=NullableType(FLOAT))
        ),
    ),
    name="phobius_has_annotation",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The phobius_rows relation fulfils the HAS_ANNOTATION use as the link "
                "from a protein to the topology the predictor states for it: each row "
                "supplies one edge, keyed by the accession and the annotation.",
                limitations=(Limitation("The edge carries no score."),),
            ),
            claims=(Claim("One topology row produces one HAS_ANNOTATION edge."),),
        ),
    ),
)
