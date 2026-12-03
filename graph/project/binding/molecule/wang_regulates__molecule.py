"""Bind the network's directed links to the REGULATES edge."""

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
from project.relation.derived.wang_regulations.relation import WangRegulations


links = WangRegulations.row_source()


wang_regulates_binding = edge_binding(
    target=RegulatesEdge,
    rows=links,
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
    name="wang_regulates",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The wang_regulations relation fulfils the REGULATES use as the link "
                "from a molecule to the molecule the network says it acts on: each row "
                "supplies one edge, keyed by the pair, the network and the sign, "
                "carrying the direction the network states.",
                limitations=(
                    Limitation(
                        "The edge carries no weight; the network states only the sign "
                        "of a link."
                    ),
                ),
            ),
            claims=(Claim("One link row yields one REGULATES edge."),),
        ),
    ),
)
