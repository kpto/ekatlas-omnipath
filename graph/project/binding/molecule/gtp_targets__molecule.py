"""Bind the ligand-target rows to the TARGETS edge."""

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

from project.graph.molecule.targets__molecule import TargetsEdge
from project.relation.source.gtp.interactions import GtpInteractions


rows = GtpInteractions.row_source()


gtp_targets_binding = edge_binding(
    target=TargetsEdge,
    rows=rows,
    bind=lambda row: EdgeValues(
        build_key=value_expression("GTOP:")
        .append(row.ligand_id.alter_rows().drop_null())
        .append("::TARGETS::UNIPROT:")
        .append(row.target_uniprot_id.alter_rows().drop_null())
        .append("::")
        .append(row.type.alter_rows().drop_null()),
        source_build_key=value_expression("GTOP:").append(
            row.ligand_id.alter_rows().drop_null()
        ),
        target_build_key=value_expression("UNIPROT:").append(
            row.target_uniprot_id.alter_rows().drop_null()
        ),
        properties=TargetsEdge(
            action=row.type,
            score=value_expression(None, logical_type=NullableType(FLOAT)),
            asserted_by=value_expression("Guide to Pharmacology"),
        ),
    ),
    name="gtp_targets",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The gtp_interactions relation fulfils the TARGETS use as the link "
                "from a ligand to the human protein the resource records it acting "
                "on: each row supplies one edge, keyed by the ligand, the target and "
                "the action type, covering every interaction the resource records and "
                "carrying the action type.",
                limitations=(
                    Limitation(
                        "A ligand and target the resource records under two action types "
                        "supplies two edges, because the types are two records; the edge "
                        "carries no score and no affinity."
                    ),
                ),
            ),
            claims=(Claim("One ligand-target row produces one TARGETS edge."),),
        ),
    ),
)
