"""Bind the drug interaction rows to the DRUG_INTERACTS_WITH edge."""

from ekatlas import (
    BindingOptions,
    Claim,
    EdgeValues,
    Limitation,
    Meaning,
    Purpose,
    edge_binding,
    value_expression,
)

from project.graph.molecule.drug_interacts_with__molecule import DrugInteractsWithEdge
from project.relation.source.ddinter.interactions import DdinterInteractions


rows = DdinterInteractions.row_source()


drug_interacts_with_binding = edge_binding(
    target=DrugInteractsWithEdge,
    rows=rows,
    bind=lambda row: EdgeValues(
        build_key=value_expression("DDINTER:")
        .append(row.ddinterid_a.alter_rows().drop_null())
        .append("::DRUG_INTERACTS_WITH::DDINTER:")
        .append(row.ddinterid_b.alter_rows().drop_null())
        .append("::")
        .append(row.level.alter_rows().drop_null()),
        source_build_key=value_expression("DDINTER:").append(
            row.ddinterid_a.alter_rows().drop_null()
        ),
        target_build_key=value_expression("DDINTER:").append(
            row.ddinterid_b.alter_rows().drop_null()
        ),
        properties=DrugInteractsWithEdge(
            severity=row.level,
            asserted_by=value_expression("DDInter"),
        ),
    ),
    name="ddinter_drug_interacts_with",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The drug_interactions relation fulfils the drug-interaction use as the "
                "link between two drugs the resource records as interacting: each row "
                "supplies one edge, keyed by the two drugs and the severity, covering "
                "every pair the resource states once per severity.",
                limitations=(
                    Limitation(
                        "A pair the resource states at two severities supplies two edges, "
                        "because the severities are two claims."
                    ),
                ),
            ),
            claims=(Claim("One interaction row produces one edge."),),
        ),
    ),
)
