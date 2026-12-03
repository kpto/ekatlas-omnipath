"""Bind the pathway membership rows to the PARTICIPATES_IN edge."""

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
from project.relation.source.wikipathways.members import WikipathwaysMembers


rows = WikipathwaysMembers.row_source()


wikipathways_participates_in_binding = edge_binding(
    target=ParticipatesInEdge,
    rows=rows,
    bind=lambda row: EdgeValues(
        build_key=value_expression("ENTREZ:")
        .append(row.member.alter_rows().drop_null())
        .append("::PARTICIPATES_IN::WIKIPATHWAYS:")
        .append(row.pathway.alter_rows().drop_null()),
        source_build_key=value_expression("ENTREZ:").append(
            row.member.alter_rows().drop_null()
        ),
        target_build_key=value_expression("WIKIPATHWAYS:").append(
            row.pathway.alter_rows().drop_null()
        ),
        properties=ParticipatesInEdge(),
    ),
    name="wikipathways_participates_in",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The wikipathways_members relation fulfils the PARTICIPATES_IN use as "
                "the link from a gene to a pathway the documents place it in: each row "
                "supplies one edge, keyed by the gene's identifier and the pathway's "
                "identifier, covering every membership the documents state.",
                limitations=(
                    Limitation(
                        "A row whose gene or pathway identifier is absent supplies no "
                        "edge; the gene is keyed in the gene system and not resolved "
                        "onto a protein."
                    ),
                ),
            ),
            claims=(Claim("One membership row produces one PARTICIPATES_IN edge."),),
        ),
    ),
)
