"""Bind the adhesion activation and inhibition rows to the REGULATES edge."""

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
from project.relation.derived.adhesome_regulations.relation import AdhesomeRegulations


regulations = AdhesomeRegulations.row_source()


adhesome_regulates_binding = edge_binding(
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
    name="adhesome_regulates",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The adhesome_regulations relation fulfils the REGULATES use as the "
                "link from the protein the resource says acts to the protein it acts "
                "on: each row supplies one edge, keyed by the pair, the source and the "
                "mechanism, covering every activation and inhibition the resource "
                "states once.",
                limitations=(
                    Limitation(
                        "The edge carries the resource's mechanism word but no weight "
                        "and no reference, because the pair relation collapses the "
                        "publications that state it."
                    ),
                ),
            ),
            claims=(Claim("One stated mechanism yields one REGULATES edge."),),
        ),
    ),
)
