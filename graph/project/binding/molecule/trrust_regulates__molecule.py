"""Bind the directed regulations to the REGULATES edge."""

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
from project.relation.derived.trrust_regulations.relation import TrrustRegulations


regulations = TrrustRegulations.row_source()


trrust_regulates_binding = edge_binding(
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
    name="trrust_regulates",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The trrust_regulations relation fulfils the REGULATES use as the link "
                "from the regulator to the target gene the resource states: each row "
                "supplies one edge, keyed by the pair, the source and the direction, "
                "covering every pair and direction the resource states once.",
                limitations=(
                    Limitation(
                        "A pair the resource states in both directions yields two edges, "
                        "because the directions are two claims; the edge carries no "
                        "weight and no reference."
                    ),
                ),
            ),
            claims=(Claim("One directed regulation yields one REGULATES edge."),),
        ),
    ),
)
