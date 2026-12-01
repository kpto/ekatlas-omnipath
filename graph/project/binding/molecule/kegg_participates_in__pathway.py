"""Bind the KEGG membership rows to the PARTICIPATES_IN edge."""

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

from project.graph.molecule.participates_in__pathway import ParticipatesInEdge
from project.relation.derived.kegg_members.relation import KeggMembers


members = KeggMembers.row_source()


kegg_participates_in_binding = edge_binding(
    target=ParticipatesInEdge,
    rows=members,
    bind=lambda row: EdgeValues(
        build_key=value_expression("UNIPROT:")
        .append(row.member)
        .append("::PARTICIPATES_IN::")
        .append(row.pathway_key),
        source_build_key=value_expression("UNIPROT:").append(row.member),
        target_build_key=row.pathway_key,
        properties=ParticipatesInEdge(),
    ),
    name="kegg_participates_in",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The kegg_members relation fulfils the PARTICIPATES_IN use as the link "
                "from a protein to a pathway the file places it in: each row supplies "
                "one edge, keyed by the protein's accession and the pathway's "
                "identifier, covering every membership the file states.",
                limitations=(
                    Limitation(
                        "A row whose accession or pathway identifier is absent supplies "
                        "no edge."
                    ),
                ),
            ),
            claims=(Claim("One membership row produces one PARTICIPATES_IN edge."),),
        ),
    ),
)
