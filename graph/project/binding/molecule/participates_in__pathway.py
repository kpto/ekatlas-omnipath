"""Bind the membership rows to the PARTICIPATES_IN edge."""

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
from project.relation.source.netpath.membership import NetpathMembership


membership = NetpathMembership.row_source()


participates_in_binding = edge_binding(
    target=ParticipatesInEdge,
    rows=membership,
    bind=lambda row: EdgeValues(
        build_key=value_expression("UNIPROT:")
        .append(row.uniprot.alter_rows().drop_null())
        .append("::PARTICIPATES_IN::")
        .append(row.pathway.alter_rows().drop_null()),
        source_build_key=value_expression("UNIPROT:").append(
            row.uniprot.alter_rows().drop_null()
        ),
        target_build_key=value_expression("NETPATH:").append(
            row.pathway.alter_rows().drop_null()
        ),
        properties=ParticipatesInEdge(),
    ),
    name="netpath_participates_in",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The membership relation fulfils the PARTICIPATES_IN use as the link "
                "from a molecule to a pathway the source places it in: each row "
                "supplies one edge, keyed by the molecule's accession and the "
                "pathway's name, covering every membership the source states.",
                limitations=(
                    Limitation(
                        "A row whose accession or pathway name is absent supplies no "
                        "edge."
                    ),
                ),
            ),
            claims=(Claim("One membership row produces one PARTICIPATES_IN edge."),),
        ),
    ),
)
