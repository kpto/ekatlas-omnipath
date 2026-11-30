"""Bind the motif instances to the HAS_ANNOTATION edge."""

from ekatlas import (
    FLOAT, BindingOptions, Claim, EdgeValues, Limitation, Meaning, NullableType,
    Purpose, edge_binding, value_expression,
)

from project.graph.molecule.has_annotation__annotation import HasAnnotationEdge
from project.relation.source.elm_inst.instances import ElmInstances


rows = ElmInstances.row_source()


elm_has_annotation_binding = edge_binding(
    target=HasAnnotationEdge,
    rows=rows,
    bind=lambda row: EdgeValues(
        build_key=value_expression("UNIPROT:")
        .append(row.primary_acc.alter_rows().drop_null())
        .append("::HAS_ANNOTATION::ELM:")
        .append(row.primary_acc.alter_rows().drop_null())
        .append("::")
        .append(row.elm_identifier.alter_rows().drop_null()),
        source_build_key=value_expression("UNIPROT:").append(
            row.primary_acc.alter_rows().drop_null()
        ),
        target_build_key=value_expression("ELM:")
        .append(row.primary_acc.alter_rows().drop_null())
        .append("::")
        .append(row.elm_identifier.alter_rows().drop_null()),
        properties=HasAnnotationEdge(
            score=value_expression(None, logical_type=NullableType(FLOAT))
        ),
    ),
    name="elm_has_annotation",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The elm_instances relation fulfils the HAS_ANNOTATION use as the link "
                "from a protein to a motif class it carries.",
                limitations=(Limitation("The edge states the class, not where it sits."),),
            ),
            claims=(Claim("One instance row produces one edge."),),
        ),
    ),
)
