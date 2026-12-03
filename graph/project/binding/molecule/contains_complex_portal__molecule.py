"""Bind the complex resource's member rows to the CONTAINS edge."""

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
from project.relation.derived.complex_portal_members.relation import (
    ComplexPortalMembers,
)


members = ComplexPortalMembers.row_source()


complex_portal_contains_binding = edge_binding(
    target=ContainsEdge,
    rows=members,
    bind=lambda row: EdgeValues(
        build_key=value_expression("COMPLEXPORTAL:")
        .append(row.complex_key)
        .append("::CONTAINS::UNIPROT:")
        .append(row.member_accession),
        source_build_key=value_expression("COMPLEXPORTAL:").append(row.complex_key),
        target_build_key=value_expression("UNIPROT:").append(row.member_accession),
        properties=ContainsEdge(
            complex_name=row.complex_name,
            reference=value_expression(None, logical_type=NullableType(STR)),
        ),
    ),
    name="complex_portal_complex_members",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The complex_portal_members relation fulfils the CONTAINS use as the "
                "link from a complex to one of the molecules it lists: each row supplies "
                "one edge, keyed by the complex and the molecule's accession, covering "
                "every member the resource lists and carrying the complex's name.",
                limitations=(
                    Limitation(
                        "The edge carries no reference; the graph reads the complex's "
                        "members and leaves the complex's citations."
                    ),
                ),
            ),
            claims=(Claim("One listed molecule produces one CONTAINS edge."),),
        ),
    ),
)
