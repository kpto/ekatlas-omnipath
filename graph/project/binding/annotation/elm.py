"""Bind the motif instances to the annotation record."""

from ekatlas import (
    BindingOptions, Claim, Limitation, Meaning, NodeValues, Purpose, node_binding,
    value_expression,
)

from project.graph.annotation.node import AnnotationNode
from project.relation.source.elm_inst.instances import ElmInstances


rows = ElmInstances.row_source()


elm_annotation_binding = node_binding(
    target=AnnotationNode,
    rows=rows,
    bind=lambda row: NodeValues(
        build_key=value_expression("ELM:")
        .append(row.primary_acc.alter_rows().drop_null())
        .append("::")
        .append(row.elm_identifier.alter_rows().drop_null()),
        properties=AnnotationNode(
            label=value_expression("motif"),
            value=row.elm_identifier,
            source=value_expression("ELM"),
            term=row.elm_identifier,
        ),
    ),
    name="elm_motif_annotation",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The elm_instances relation fulfils the annotation use as one motif a "
                "protein carries: each row supplies one annotation, keyed by the protein "
                "and the class.",
                limitations=(Limitation("The annotation states the class, not its position."),),
            ),
            claims=(Claim("One instance row produces one annotation node."),),
        ),
    ),
)
