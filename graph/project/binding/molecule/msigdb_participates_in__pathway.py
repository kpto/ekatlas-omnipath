"""Bind the gene-set membership rows to the PARTICIPATES_IN edge."""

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
from project.relation.derived.msigdb_members.relation import MsigdbMembers


members = MsigdbMembers.row_source()


msigdb_participates_in_binding = edge_binding(
    target=ParticipatesInEdge,
    rows=members,
    bind=lambda row: EdgeValues(
        build_key=value_expression("HGNC:")
        .append(row.member)
        .append("::PARTICIPATES_IN::")
        .append(row.pathway_key),
        source_build_key=value_expression("HGNC:").append(row.member),
        target_build_key=row.pathway_key,
        properties=ParticipatesInEdge(),
    ),
    name="msigdb_participates_in",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The msigdb_members relation fulfils the PARTICIPATES_IN use as the link "
                "from a gene to a gene set that lists it: each row supplies one edge, "
                "keyed by the gene's symbol and the set's identifier, covering every "
                "membership the file states.",
                limitations=(
                    Limitation(
                        "A row whose gene symbol or set identifier is absent supplies no "
                        "edge."
                    ),
                ),
            ),
            claims=(Claim("One membership row produces one PARTICIPATES_IN edge."),),
        ),
    ),
)
