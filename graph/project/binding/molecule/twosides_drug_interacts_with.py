"""Bind the resource's drug interaction rows to the DRUG_INTERACTS_WITH edge."""

from ekatlas import (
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

from project.graph.molecule.drug_interacts_with__molecule import (
    DrugInteractsWithEdge,
)
from project.relation.source.twosides.interactions import TwosidesInteractions


rows = TwosidesInteractions.row_source()


twosides_drug_interacts_with_binding = edge_binding(
    target=DrugInteractsWithEdge,
    rows=rows,
    bind=lambda row: EdgeValues(
        build_key=value_expression("RXNORM:")
        .append(row.drug_1_rxnorm_id.alter_rows().drop_null())
        .append("::DRUG_INTERACTS_WITH::RXNORM:")
        .append(row.drug_2_rxnorm_id.alter_rows().drop_null())
        .append("::TWOSIDES"),
        source_build_key=value_expression("RXNORM:").append(
            row.drug_1_rxnorm_id.alter_rows().drop_null()
        ),
        target_build_key=value_expression("RXNORM:").append(
            row.drug_2_rxnorm_id.alter_rows().drop_null()
        ),
        properties=DrugInteractsWithEdge(
            severity=value_expression(None, logical_type=NullableType(STR)),
            asserted_by=value_expression("TWOSIDES"),
        ),
    ),
    name="twosides_drug_interacts_with",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The twosides_interactions relation fulfils the drug-interaction use "
                "as the link between two drugs the resource records in one reported "
                "pair: each row supplies one edge, keyed by the two drugs and the "
                "source, covering every pair the resource reports once.",
                limitations=(
                    Limitation(
                        "The edge states the pair and no severity; the resource states "
                        "the adverse event and its statistic per event and the graph "
                        "leaves them, because the drug interaction record carries "
                        "neither."
                    ),
                ),
            ),
            claims=(Claim("One reported drug pair produces one edge."),),
        ),
    ),
)
