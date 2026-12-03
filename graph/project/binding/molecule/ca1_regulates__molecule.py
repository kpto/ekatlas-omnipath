"""Bind the map's directed relations to the REGULATES edge."""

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
from project.relation.derived.ca1_regulations.relation import Ca1Regulations


relations = Ca1Regulations.row_source()


ca1_regulates_binding = edge_binding(
    target=RegulatesEdge,
    rows=relations,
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
    name="ca1_regulates",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The ca1_regulations relation fulfils the REGULATES use as the link "
                "from a protein to a protein the map says it acts on: each row supplies "
                "one edge, keyed by the pair, the map and the sign, carrying the effect "
                "the map states.",
                limitations=(
                    Limitation(
                        "The edge carries no weight and no citation; the map's cited "
                        "publication is left on the relation's row."
                    ),
                ),
            ),
            claims=(Claim("One relation row yields one REGULATES edge."),),
        ),
    ),
)
