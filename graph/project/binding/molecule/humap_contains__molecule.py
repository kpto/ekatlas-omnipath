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
from project.relation.derived.humap_members.relation import HumapMembers


members = HumapMembers.row_source()


humap_contains_binding = edge_binding(
    target=ContainsEdge,
    rows=members,
    bind=lambda row: EdgeValues(
        build_key=row.complex_key.append("::CONTAINS::").append(
            row.member_accession
        ),
        source_build_key=value_expression("HUMAP:").append(row.complex_key),
        target_build_key=value_expression("UNIPROT:").append(
            row.member_accession
        ),
        properties=ContainsEdge(
            complex_name=value_expression(None, logical_type=NullableType(STR)),
            reference=value_expression(None, logical_type=NullableType(STR)),
        ),
    ),
    name="humap_complex_members",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The humap_members relation fulfils the CONTAINS use as the link from a "
                "predicted complex to one of the subunits it lists: each row supplies "
                "one edge, keyed by the complex identifier and the subunit accession, "
                "covering every listed subunit across the resource's releases.",
                limitations=(
                    Limitation(
                        "The edge carries no name and no reference, because the "
                        "resource states none for a predicted complex; a complex id "
                        "carries its release prefix, so the two releases are distinct."
                    ),
                ),
            ),
            claims=(Claim("One listed subunit produces one CONTAINS edge."),),
        ),
    ),
)
