"""Bind the merged regulome to the REGULATES edge."""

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
from project.relation.derived.collectri2_regulations.relation import (
    CollecTri2Regulations,
)


regulations = CollecTri2Regulations.row_source()


collectri2_regulates_binding = edge_binding(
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
    name="collectri2_regulates",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The collectri2_regulations relation fulfils the REGULATES use as the "
                "link from the transcription factor to the target gene the merged "
                "resource states it regulates: each row supplies one edge, keyed by "
                "the pair, the source and the sign, covering every pair the resource "
                "states and carrying the sign.",
                limitations=(
                    Limitation(
                        "The edge carries no weight and no reference; the relation "
                        "carries the sign of regulation the resource states."
                    ),
                ),
            ),
            claims=(Claim("One merged regulation row yields one REGULATES edge."),),
        ),
    ),
)
