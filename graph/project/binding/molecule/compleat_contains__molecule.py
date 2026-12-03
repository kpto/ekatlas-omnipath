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
from project.relation.derived.compleat_members.relation import CompleatMembers


members = CompleatMembers.row_source()


compleat_contains_binding = edge_binding(
    target=ContainsEdge,
    rows=members,
    bind=lambda row: EdgeValues(
        build_key=row.complex_key.append("::CONTAINS::").append(
            row.member_accession
        ),
        source_build_key=value_expression("COMPLEAT:").append(row.complex_key),
        target_build_key=value_expression("ENTREZ:").append(
            row.member_accession
        ),
        properties=ContainsEdge(
            complex_name=row.complex_name,
            reference=value_expression(None, logical_type=NullableType(STR)),
        ),
    ),
    name="compleat_complex_members",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The compleat_members relation fulfils the CONTAINS use as the link from "
                "a predicted complex to one of the genes it lists: each row supplies "
                "one edge, keyed by the complex identifier and the gene identifier, "
                "covering every listed gene and carrying the complex's name.",
                limitations=(
                    Limitation(
                        "The edge carries no reference, because the resource states "
                        "none; the source states membership as a list, so the edge "
                        "asserts that the complex lists the gene and nothing about how "
                        "many copies or in what order."
                    ),
                ),
            ),
            claims=(Claim("One listed gene produces one CONTAINS edge."),),
        ),
    ),
)
