"""Bind the predicted-complex membership rows to the CONTAINS edge."""

from ekatlas import (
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

from project.graph.molecule.contains__molecule import ContainsEdge
from project.relation.derived.havugimana_members.relation import HavugimanaMembers


members = HavugimanaMembers.row_source()


havugimana_contains_binding = edge_binding(
    target=ContainsEdge,
    rows=members,
    bind=lambda row: EdgeValues(
        build_key=row.complex_key.append("::CONTAINS::").append(
            row.member_accession
        ),
        source_build_key=value_expression("HAVUGIMANA:").append(row.complex_key),
        target_build_key=value_expression("UNIPROT:").append(
            row.member_accession
        ),
        properties=ContainsEdge(
            complex_name=value_expression(None, logical_type=NullableType(STR)),
            reference=value_expression(None, logical_type=NullableType(STR)),
        ),
    ),
    name="havugimana_complex_members",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The havugimana_members relation fulfils the CONTAINS use as the link "
                "from a predicted complex to one of the subunits it lists: each row "
                "supplies one edge, keyed by the complex identifier and the subunit "
                "accession, covering every listed subunit.",
                limitations=(
                    Limitation(
                        "The edge carries no name and no reference, because the "
                        "resource states none for a predicted complex; the source "
                        "states membership as a list, so the edge asserts that the "
                        "complex lists the subunit and nothing about how many copies or "
                        "in what order."
                    ),
                ),
            ),
            claims=(Claim("One listed subunit produces one CONTAINS edge."),),
        ),
    ),
)
