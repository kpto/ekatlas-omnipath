"""Bind the network's factor to microRNA pairs to the REGULATES edge."""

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
from project.relation.derived.encode_regulations.relation import (
    EncodeRegulations,
)


regulations = EncodeRegulations.row_source()


encode_regulates_binding = edge_binding(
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
    name="encode_regulates",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The encode_regulations relation fulfils the REGULATES use as the link "
                "from the transcription factor to the microRNA the network states: each "
                "row supplies one edge, keyed by the pair, the network and the sign.",
                limitations=(
                    Limitation(
                        "The network states no direction of effect, so every edge's "
                        "sign is unstated."
                    ),
                ),
            ),
            claims=(Claim("One factor and microRNA row yields one edge."),),
        ),
    ),
)
