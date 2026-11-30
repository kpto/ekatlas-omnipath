"""Bind the reported pairs to the annotation record."""

from ekatlas import (
    BindingOptions,
    Claim,
    Limitation,
    Meaning,
    NodeValues,
    Purpose,
    node_binding,
    value_expression,
)

from project.graph.annotation.node import AnnotationNode
from project.relation.derived.offsides_pairs.relation import OffsidesPairs


pairs = OffsidesPairs.row_source()


offsides_annotation_binding = node_binding(
    target=AnnotationNode,
    rows=pairs,
    bind=lambda row: NodeValues(
        build_key=value_expression("OFFSIDES:")
        .append(row.drug_id)
        .append("::")
        .append(row.term_id),
        properties=AnnotationNode(
            label=value_expression("side effect"),
            value=row.event_name,
            source=value_expression("OFFSIDES"),
            term=row.term_id,
        ),
    ),
    name="offsides_side_effect_annotation",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The offsides_pairs relation fulfils the annotation use as one thing the "
                "resource reports about a drug: each row supplies one annotation, keyed "
                "by the drug and the vocabulary concept, covering every reported pair "
                "whose event the vocabulary publishes.",
                limitations=(
                    Limitation(
                        "The annotation states the event; the counts and the score the "
                        "row states are not carried."
                    ),
                ),
            ),
            claims=(Claim("One reported pair produces one annotation node."),),
        ),
    ),
)
