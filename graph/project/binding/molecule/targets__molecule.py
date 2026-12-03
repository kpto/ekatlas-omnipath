"""Bind the drug-gene interaction rows to the TARGETS edge."""

from ekatlas import (
    FLOAT,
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

from project.graph.molecule.targets__molecule import TargetsEdge
from project.relation.derived.cancerdrugs_targets.relation import (
    CancerdrugsTargets,
)
from project.relation.source.dgidb.interactions import DgidbInteractions
from project.relation.source.drugcentral.interactions import (
    DrugCentralInteractions,
)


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


drug_central = DrugCentralInteractions.row_source()


drugcentral_targets_binding = edge_binding(
    target=TargetsEdge,
    rows=drug_central,
    bind=lambda row: EdgeValues(
        build_key=row.struct_id.alter_rows()
        .drop_null()
        .append("::TARGETS::")
        .append(row.accession.alter_rows().drop_null())
        .append("::")
        .append(row.act_type.alter_rows().drop_null()),
        source_build_key=value_expression("DRUGCENTRAL:").append(
            row.struct_id.alter_rows().drop_null()
        ),
        target_build_key=value_expression("UNIPROT:").append(
            row.accession.alter_rows().drop_null()
        ),
        properties=TargetsEdge(
            action=row.action_type,
            score=row.act_value,
            asserted_by=value_expression("DrugCentral"),
        ),
    ),
    name="drugcentral_targets",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The drug_targets relation fulfils the TARGETS use as the link from a "
                "small molecule to the protein the resource records it acting on: each "
                "row supplies one edge, keyed by the drug identifier, the target "
                "accession and the kind of activity, covering every measured activity "
                "the resource states and carrying the action, the value and the "
                "resource as the asserting database.",
                limitations=(
                    Limitation(
                        "A row whose drug or target identifier is absent supplies no "
                        "edge; the value's unit and assay are not carried, so two "
                        "activities are not comparable from the edge alone."
                    ),
                ),
            ),
            claims=(Claim("One drug-target row produces one edge."),),
        ),
    ),
)


cancer_pairs = CancerdrugsTargets.row_source()


cancerdrugs_targets_binding = edge_binding(
    target=TargetsEdge,
    rows=cancer_pairs,
    bind=lambda row: EdgeValues(
        build_key=row.drug_key.append("::TARGETS::")
        .append(row.target_key)
        .append("::CancerDrugs_DB"),
        source_build_key=row.drug_key,
        target_build_key=row.target_key,
        properties=TargetsEdge(
            action=value_expression(None, logical_type=NullableType(STR)),
            score=value_expression(None, logical_type=NullableType(FLOAT)),
            asserted_by=value_expression("CancerDrugs_DB"),
        ),
    ),
    name="cancerdrugs_targets",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The cancerdrugs_targets relation fulfils the TARGETS use as the link "
                "from a drug to a gene the resource lists it acting on: each row "
                "supplies one edge, keyed by the drug identifier and the gene symbol, "
                "covering every pair the resource lists.",
                limitations=(
                    Limitation(
                        "The edge carries no action and no score, because the resource "
                        "states a target list and not a reported action or potency."
                    ),
                ),
            ),
            claims=(Claim("One drug-target pair produces one TARGETS edge."),),
        ),
    ),
)
