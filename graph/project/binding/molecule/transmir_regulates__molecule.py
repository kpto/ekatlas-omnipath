"""Bind the transcription factor to microRNA rows to the REGULATES edge."""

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

from project.graph.molecule.regulates__molecule import RegulatesEdge
from project.relation.derived.transmir_regulations.relation import TransmirRegulations


regulations = TransmirRegulations.row_source()


transmir_regulates_binding = edge_binding(
    target=RegulatesEdge,
    rows=regulations,
    bind=lambda row: EdgeValues(
        build_key=(
            row.left_key.append("::REGULATES::")
            .append(row.right_key)
            .append("::")
            .append(row.asserted_by)
            .append("::")
            .append(row.sign)
        ),
        source_build_key=row.left_key,
        target_build_key=row.right_key,
        properties=RegulatesEdge(
            weight=value_expression(None, logical_type=NullableType(FLOAT)),
            sign=row.sign,
            asserted_by=row.asserted_by,
        ),
    ),
    name="transmir_regulates",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The transmir_regulations relation fulfils the REGULATES use as the "
                "link from the transcription factor to the microRNA the resource "
                "states: each row supplies one edge, keyed by the pair, the source "
                "and the effect, covering every pair and effect the resource states "
                "once.",
                limitations=(
                    Limitation(
                        "A pair the resource states with two effects yields two "
                        "edges, because the effects are two claims; the edge carries "
                        "no weight and no reference."
                    ),
                ),
            ),
            claims=(Claim("One stated regulation yields one REGULATES edge."),),
        ),
    ),
)
