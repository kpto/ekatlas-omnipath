"""Bind the curated transcription regulation pairs to the REGULATES edge."""

from ekatlas import (
    FLOAT,
    STR,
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
from project.relation.derived.regulation_pairs.relation import RegulationPairs


pairs = RegulationPairs.row_source()


htri_regulates_binding = edge_binding(
    target=RegulatesEdge,
    rows=pairs,
    bind=lambda row: EdgeValues(
        build_key=(
            row.left_key.append("::REGULATES::")
            .append(row.right_key)
            .append("::")
            .append(row.asserted_by)
        ),
        source_build_key=row.left_key,
        target_build_key=row.right_key,
        properties=RegulatesEdge(
            weight=value_expression(None, logical_type=NullableType(FLOAT)),
            sign=value_expression(None, logical_type=NullableType(STR)),
            asserted_by=row.asserted_by
        ),
    ),
    name="htri_regulates",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The regulation_pairs relation fulfils the REGULATES use as the link "
                "from the transcription factor to the target gene the resource states: "
                "each row supplies one edge, keyed by the pair and the source, "
                "covering every pair the resource states exactly once.",
                limitations=(
                    Limitation(
                        "The edge states the pair and its source; it carries no sign, "
                        "no weight, no technique and no reference, because the resource "
                        "states them per observation and the pair relation keeps one "
                        "row per pair."
                    ),
                ),
            ),
            claims=(Claim("One regulation pair yields one REGULATES edge."),),
        ),
    ),
)
