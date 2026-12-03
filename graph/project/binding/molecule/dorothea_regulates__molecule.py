"""Bind the regulons to the REGULATES edge."""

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
from project.relation.derived.dorothea_regulations.relation import (
    DorotheaRegulations,
)


regulations = DorotheaRegulations.row_source()


dorothea_regulates_binding = edge_binding(
    target=RegulatesEdge,
    rows=regulations,
    bind=lambda row: EdgeValues(
        build_key=row.left_key.append("::REGULATES::")
        .append(row.right_key)
        .append("::")
        .append(row.asserted_by)
        .append("::")
        .append(row.sign),
        source_build_key=row.left_key,
        target_build_key=row.right_key,
        properties=RegulatesEdge(
            weight=value_expression(None, logical_type=NullableType(FLOAT)),
            sign=row.sign,
            asserted_by=row.asserted_by,
        ),
    ),
    name="dorothea_regulates",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The dorothea_regulations relation fulfils the REGULATES use as the "
                "link from the transcription factor to the target gene the resource "
                "states it regulates: each row supplies one edge, keyed by the pair, "
                "the source and the mode, covering every pair the resource states and "
                "carrying the mode of regulation.",
                limitations=(
                    Limitation(
                        "The edge carries no weight and no reference; the resource's "
                        "confidence letter is carried on the relation, not the edge."
                    ),
                ),
            ),
            claims=(Claim("One regulon row yields one REGULATES edge."),),
        ),
    ),
)
