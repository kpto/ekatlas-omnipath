"""Bind the Reactome membership rows to the PARTICIPATES_IN edge."""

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
from project.relation.derived.reactome_members.relation import ReactomeMembers


members = ReactomeMembers.row_source()


reactome_participates_in_binding = edge_binding(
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
    name="reactome_participates_in",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The reactome_members relation fulfils the PARTICIPATES_IN use as the "
                "link from a protein to a pathway the database places it in: each row "
                "supplies one edge, keyed by the protein's accession and the pathway's "
                "identifier, covering every membership the mapping states.",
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
