"""Bind the reported pairs to the HAS_ANNOTATION edge."""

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
from project.relation.derived.offsides_pairs.relation import OffsidesPairs


pairs = OffsidesPairs.row_source()


offsides_has_annotation_binding = edge_binding(
    target=HasAnnotationEdge,
    rows=pairs,
    bind=lambda row: EdgeValues(
        build_key=value_expression("RXNORM:")
        .append(row.drug_id)
        .append("::HAS_ANNOTATION::OFFSIDES:")
        .append(row.drug_id)
        .append("::")
        .append(row.term_id),
        source_build_key=value_expression("RXNORM:").append(row.drug_id),
        target_build_key=value_expression("OFFSIDES:")
        .append(row.drug_id)
        .append("::")
        .append(row.term_id),
        properties=HasAnnotationEdge(
            score=value_expression(None, logical_type=NullableType(FLOAT))
        ),
    ),
    name="offsides_has_annotation",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The offsides_pairs relation fulfils the HAS_ANNOTATION use as the link "
                "from a drug to an event reported for it: each row supplies one edge, "
                "keyed by the drug and the vocabulary concept, covering every reported "
                "pair whose event the vocabulary publishes.",
                limitations=(
                    Limitation(
                        "The edge states the report, not a rate or a cause; the score the "
                        "resource computes is not carried."
                    ),
                ),
            ),
            claims=(Claim("One reported pair produces one edge."),),
        ),
    ),
)
