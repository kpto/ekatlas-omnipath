"""Bind the drug-gene interaction rows to the TARGETS edge."""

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

from project.graph.molecule.targets__molecule import TargetsEdge
from project.relation.source.dgidb.interactions import DgidbInteractions


interactions = DgidbInteractions.row_source()


targets_binding = edge_binding(
    target=TargetsEdge,
    rows=interactions,
    bind=lambda row: EdgeValues(
        build_key=row.gene_name.alter_rows()
        .drop_null()
        .append("::TARGETS::")
        .append(row.drug_concept_id.alter_rows().drop_null())
        .append("::")
        .append(row.interaction_source_db_name.alter_rows().drop_null())
        .append("::")
        .append(row.interaction_type.default_to("unspecified action")),
        source_build_key=row.drug_concept_id.alter_rows().drop_null(),
        target_build_key=value_expression("HGNC:").append(
            row.gene_name.alter_rows().drop_null()
        ),
        properties=TargetsEdge(
            action=row.interaction_type,
            score=row.interaction_score,
            asserted_by=row.interaction_source_db_name,
        ),
    ),
    name="dgidb_targets",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The interactions relation fulfils the TARGETS use as the link from a "
                "small molecule to the molecule the database reports it acting on: "
                "each row supplies one edge, keyed by the gene, the drug, the "
                "asserting database and the reported action, covering every report "
                "the resource merges and carrying the action, the score and the "
                "database.",
                limitations=(
                    Limitation(
                        "A row whose gene symbol or drug identifier is absent supplies "
                        "no edge, and a report whose database states no action is "
                        "keyed as one unspecified action rather than dropped."
                    ),
                ),
            ),
            claims=(Claim("One interaction row produces one TARGETS edge."),),
        ),
    ),
)
