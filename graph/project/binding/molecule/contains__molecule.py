"""Bind the complex membership rows to the CONTAINS edge."""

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

from project.graph.molecule.contains__molecule import ContainsEdge
from project.relation.derived.complex_members.relation import ComplexMembers


members = ComplexMembers.row_source()


contains_binding = edge_binding(
    target=ContainsEdge,
    rows=members,
    bind=lambda row: EdgeValues(
        build_key=row.complex_key.append("::CONTAINS::").append(
            row.member_accession
        ),
        source_build_key=value_expression("CORUM:").append(row.complex_key),
        target_build_key=value_expression("UNIPROT:").append(
            row.member_accession
        ),
        properties=ContainsEdge(
            complex_name=row.complex_name,
            reference=row.reference,
        ),
    ),
    name="corum_complex_members",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The complex_members relation fulfils the CONTAINS use as the link "
                "from a complex to one of the subunits it lists: each row supplies one "
                "edge, keyed by the complex identifier and the subunit accession, "
                "covering every listed subunit and carrying the complex's name and "
                "reference.",
                limitations=(
                    Limitation(
                        "The source states membership as a list, so the edge asserts "
                        "that the complex lists the subunit and nothing about how many "
                        "copies or in what order."
                    ),
                ),
            ),
            claims=(Claim("One listed subunit produces one CONTAINS edge."),),
        ),
    ),
)
