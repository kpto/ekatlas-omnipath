"""Bind the pathway-figure membership rows to the PARTICIPATES_IN edge."""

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
from project.relation.derived.pfocr_members.relation import PfocrMembers


members = PfocrMembers.row_source()


pfocr_participates_in_binding = edge_binding(
    target=ParticipatesInEdge,
    rows=members,
    bind=lambda row: EdgeValues(
        build_key=value_expression("ENTREZ:")
        .append(row.member)
        .append("::PARTICIPATES_IN::")
        .append(row.pathway_key),
        source_build_key=value_expression("ENTREZ:").append(row.member),
        target_build_key=row.pathway_key,
        properties=ParticipatesInEdge(),
    ),
    name="pfocr_participates_in",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The pfocr_members relation fulfils the PARTICIPATES_IN use as the link "
                "from a gene to a pathway figure that places it: each row supplies one "
                "edge, keyed by the gene's identifier and the figure's identifier, "
                "covering every membership the file states.",
                limitations=(
                    Limitation(
                        "A row whose gene identifier or figure identifier is absent "
                        "supplies no edge."
                    ),
                ),
            ),
            claims=(Claim("One membership row produces one PARTICIPATES_IN edge."),),
        ),
    ),
)
